"""
Validates miCursos files: the root index.json, every course.json it
lists and the unit content files (exercise banks, comprehension texts,
game dictionaries, pronunciation sentences and writing tasks; H15 of
miA2F) each course lists, against the v1 format documented in
README.md.
---
Valida los archivos de miCursos: el index.json raíz, cada course.json
que enumera y los archivos de contenido por unidad (bancos de
ejercicios, textos de comprensión, diccionarios de juegos, frases de
pronunciación y tareas de redacción; H15 de miA2F) que lista cada
curso, contra el formato v1 documentado en README.md.

Uso / Usage:
    python3 tools/validate_course.py [ruta_raiz_del_repositorio]
"""

import json
import os
import sys
from datetime import datetime

SCHEMA_VERSION = 1
CONCEPT_TYPES = ("grammar", "vocabulary", "communication", "phonetics")
LOG_FILE_NAME = "validate_course.log"
TEACHING_FIELDS = ("languageName", "voiceLocale", "examReference",
                   "comprehensionQuestionsIn")
QUESTION_LANGUAGES = ("target", "instruction")
EXERCISE_TYPES = ("choice", "gap")
CHOICE_OPTIONS = 4
GAP_MARK = "___"
COMPREHENSION_KINDS = ("listening", "reading")
SPEAKERS = ("A", "B")
MIN_QUESTIONS = 3
PAIR_GAMES = ("related", "bilingual", "participles", "feminine",
              "opposites")
QUICK_PACES = ("quick", "read", "listen")
QUICK_MIN_OPTIONS = 2
QUICK_MAX_OPTIONS = 4
QUICK_OPTIONAL_TEXTS = ("hint", "say", "why")

_log_file = None


def _log(message):
    """
    Prints a timestamped line and appends it to the log file, flushing
    both at once.
    ---
    Imprime una línea con hora y la añade al archivo de log, vaciando
    los dos búferes a la vez.
    """
    line = "[%s] %s" % (datetime.now().strftime("%H:%M:%S"), message)
    print(line, flush=True)
    if _log_file is not None:
        _log_file.write(line + "\n")
        _log_file.flush()


def _log_plain(message):
    """
    Same as _log but without timestamp, for the final summary.
    ---
    Igual que _log pero sin hora, para el resumen final.
    """
    print(message, flush=True)
    if _log_file is not None:
        _log_file.write(message + "\n")
        _log_file.flush()


class Report:
    """
    Collects validation errors for one file.
    ---
    Reúne los errores de validación de un archivo.
    """

    def __init__(self, path):
        self.path = path
        self.errors = []

    def error(self, where, message):
        """
        Records and logs an error.
        ---
        Registra y escribe en el log un error.
        """
        text = "%s: %s" % (where, message)
        self.errors.append(text)
        _log("  ERROR %s" % text)


def _require(report, obj, key, kind, where):
    """
    Checks that obj[key] exists and has the expected type.
    ---
    Comprueba que obj[key] existe y tiene el tipo esperado.
    """
    if not isinstance(obj, dict) or key not in obj:
        report.error(where, "falta el campo '%s'" % key)
        return None
    value = obj[key]
    if not isinstance(value, kind) or isinstance(value, bool) and \
            kind is not bool:
        report.error(where, "'%s' no es del tipo esperado" % key)
        return None
    if isinstance(value, (str, list)) and len(value) == 0:
        report.error(where, "'%s' está vacío" % key)
        return None
    return value


def _check_text_list(report, items, where):
    """
    Checks a non-empty list of non-empty strings.
    ---
    Comprueba una lista no vacía de cadenas no vacías.
    """
    for index, item in enumerate(items, start=1):
        if not isinstance(item, str) or not item.strip():
            report.error("%s[%d]" % (where, index),
                         "texto vacío o no válido")


def _check_teaching(report, teaching):
    """
    Checks the optional teaching sheet: every field optional, but if
    present it must be a non-empty string, and
    comprehensionQuestionsIn must be 'target' or 'instruction'.
    ---
    Comprueba la ficha didáctica opcional: todos los campos son
    opcionales, pero si están deben ser texto no vacío, y
    comprehensionQuestionsIn debe ser 'target' o 'instruction'.
    """
    if teaching is None:
        return
    if not isinstance(teaching, dict):
        report.error("teaching", "debe ser un objeto")
        return
    for key, value in teaching.items():
        if key not in TEACHING_FIELDS:
            report.error("teaching", "campo desconocido '%s'" % key)
        elif not isinstance(value, str) or not value.strip():
            report.error("teaching", "'%s' debe ser texto no vacío" % key)
    questions = teaching.get("comprehensionQuestionsIn")
    if isinstance(questions, str) and questions not in QUESTION_LANGUAGES:
        report.error("teaching", "comprehensionQuestionsIn debe ser "
                     "'target' o 'instruction'")


def validate_course(path, expected, root):
    """
    Validates one course.json against the index entry that points to
    it. Returns the Report.
    ---
    Valida un course.json contra la entrada del índice que apunta a
    él. Devuelve el Report.
    """
    report = Report(path)
    _log("Validando %s" % path)
    try:
        with open(path, encoding="utf-8") as handle:
            course = json.load(handle)
    except (OSError, ValueError) as exc:
        report.error(path, "no se puede leer como JSON (%s)" % exc)
        return report

    if course.get("schemaVersion") != SCHEMA_VERSION:
        report.error("curso", "schemaVersion debe ser %d" % SCHEMA_VERSION)
    for key in ("id", "language", "level"):
        value = _require(report, course, key, str, "curso")
        if value is not None and value != expected.get(key):
            report.error("curso", "'%s' no coincide con index.json" % key)
    version = _require(report, course, "version", int, "curso")
    if version is not None and version != expected.get("version"):
        report.error("curso", "'version' no coincide con index.json")
    _require(report, course, "title", str, "curso")
    instruction = _require(report, course, "instructionLanguage", str,
                           "curso")
    if instruction is not None and instruction != "es":
        report.error("curso", "instructionLanguage debe ser 'es': la "
                     "app está en castellano")
    _check_teaching(report, course.get("teaching"))
    content_entries = course.get("content")
    games = _check_games(report, course.get("games"))

    course_id = course.get("id", "")
    source_ids = set()
    for index, source in enumerate(
            _require(report, course, "sources", list, "curso") or [],
            start=1):
        where = "sources[%d]" % index
        source_id = _require(report, source, "id", str, where)
        _require(report, source, "title", str, where)
        if source_id in source_ids:
            report.error(where, "id de fuente repetido '%s'" % source_id)
        if source_id:
            source_ids.add(source_id)

    seen_ids = set()
    units = _require(report, course, "units", list, "curso") or []
    for unit_index, unit in enumerate(units, start=1):
        where = "units[%d]" % unit_index
        unit_id = _require(report, unit, "id", str, where)
        number = _require(report, unit, "number", int, where)
        if number is not None and number != unit_index:
            report.error(where, "number debe ser %d" % unit_index)
        _require(report, unit, "title", str, where)
        if unit_id:
            if not unit_id.startswith(course_id + "."):
                report.error(where, "el id debe empezar por '%s.'"
                             % course_id)
            if unit_id in seen_ids:
                report.error(where, "id repetido '%s'" % unit_id)
            seen_ids.add(unit_id)

        for can_index, can_do in enumerate(
                _require(report, unit, "canDo", list, where) or [],
                start=1):
            can_where = "%s.canDo[%d]" % (where, can_index)
            _require(report, can_do, "text", str, can_where)
            source = _require(report, can_do, "sourceId", str, can_where)
            if source and source not in source_ids:
                report.error(can_where, "sourceId desconocido '%s'" % source)

        concepts = _require(report, unit, "concepts", list, where) or []
        for concept_index, concept in enumerate(concepts, start=1):
            c_where = "%s.concepts[%d]" % (where, concept_index)
            concept_id = _require(report, concept, "id", str, c_where)
            if concept_id:
                if unit_id and not concept_id.startswith(unit_id + "."):
                    report.error(c_where, "el id debe empezar por '%s.'"
                                 % unit_id)
                if concept_id in seen_ids:
                    report.error(c_where, "id repetido '%s'" % concept_id)
                seen_ids.add(concept_id)
            kind = _require(report, concept, "type", str, c_where)
            if kind and kind not in CONCEPT_TYPES:
                report.error(c_where, "type no válido '%s'" % kind)
            _require(report, concept, "title", str, c_where)
            _require(report, concept, "explanation", str, c_where)
            examples = _require(report, concept, "examples", list, c_where)
            if examples:
                _check_text_list(report, examples, c_where + ".examples")
            for source in _require(report, concept, "sourceIds", list,
                                   c_where) or []:
                if source not in source_ids:
                    report.error(c_where,
                                 "sourceId desconocido '%s'" % source)
        _log("  Unidad %d: %d conceptos revisados"
             % (unit_index, len(concepts)))
    if content_entries is not None:
        _check_content_entries(report, course, content_entries, root,
                               games)
    return report


def _check_games(report, games):
    """
    Checks the optional "games" catalog of course.json (quick-choice
    games of miA2F, S7) and returns {id: pace}.
    ---
    Comprueba el catálogo opcional «games» de course.json (juegos de
    elección rápida de miA2F, S7) y devuelve {id: ritmo}.
    """
    found = {}
    if games is None:
        return found
    if not isinstance(games, list):
        report.error("games", "debe ser una lista")
        return found
    for index, game in enumerate(games, start=1):
        where = "games[%d]" % index
        game_id = _require(report, game, "id", str, where)
        for key in ("title", "icon", "description"):
            _require(report, game, key, str, where)
        pace = game.get("pace", "quick") if isinstance(game, dict) \
            else "quick"
        if pace not in QUICK_PACES:
            report.error(where, "pace debe ser uno de %s"
                         % ", ".join(QUICK_PACES))
        if game_id:
            if game_id in found:
                report.error(where, "id de juego repetido '%s'" % game_id)
            found[game_id] = pace
    return found


def _check_content_entries(report, course, entries, root, games):
    """
    Checks the optional "content" list of course.json (one entry per
    unit with its file and version) and validates each file.
    ---
    Comprueba la lista opcional «content» de course.json (una entrada
    por unidad con su archivo y versión) y valida cada archivo.
    """
    if not isinstance(entries, list):
        report.error("content", "debe ser una lista")
        return
    units = {u.get("id"): u for u in course.get("units", [])
             if isinstance(u, dict)}
    seen = set()
    for index, entry in enumerate(entries, start=1):
        where = "content[%d]" % index
        unit_id = _require(report, entry, "unitId", str, where)
        rel = _require(report, entry, "path", str, where)
        version = _require(report, entry, "version", int, where)
        if unit_id is None or rel is None or version is None:
            continue
        if unit_id not in units:
            report.error(where, "unitId desconocido '%s'" % unit_id)
            continue
        if unit_id in seen:
            report.error(where, "unidad repetida '%s'" % unit_id)
        seen.add(unit_id)
        validate_content(report, os.path.join(root, rel), units[unit_id],
                         version, games)


def _check_choice(report, item, where):
    """
    Checks a 4-option question: one right option, distinct texts, and
    an explanation ("why") on every wrong one.
    ---
    Comprueba una pregunta de 4 opciones: una sola correcta, textos
    distintos y explicación («why») en cada incorrecta.
    """
    options = _require(report, item, "options", list, where) or []
    if options and len(options) != CHOICE_OPTIONS:
        report.error(where, "debe tener %d opciones" % CHOICE_OPTIONS)
    texts = set()
    right = 0
    for o_index, option in enumerate(options, start=1):
        o_where = "%s.options[%d]" % (where, o_index)
        text = _require(report, option, "text", str, o_where)
        if text is not None:
            if text.strip().lower() in texts:
                report.error(o_where, "opción repetida '%s'" % text)
            texts.add(text.strip().lower())
        if isinstance(option, dict) and option.get("correct") is True:
            right += 1
        else:
            _require(report, option, "why", str, o_where)
    if options and right != 1:
        report.error(where, "debe haber exactamente una opción correcta")


def _check_ids(report, item, where, prefix, seen):
    """
    Checks an id: present, prefixed and not repeated in the file.
    ---
    Comprueba un id: presente, con prefijo y sin repetir en el archivo.
    """
    item_id = _require(report, item, "id", str, where)
    if item_id:
        if not item_id.startswith(prefix + "."):
            report.error(where, "el id debe empezar por '%s.'" % prefix)
        if item_id in seen:
            report.error(where, "id repetido '%s'" % item_id)
        seen.add(item_id)
    return item_id


def _check_concept(report, item, where, concept_ids, key="conceptId"):
    """
    Checks that item[key] is a concept of the unit.
    ---
    Comprueba que item[key] es un concepto de la unidad.
    """
    concept = _require(report, item, key, str, where)
    if concept and concept not in concept_ids:
        report.error(where, "concepto desconocido '%s'" % concept)
    return concept


def validate_content(report, path, unit, version, games):
    """
    Validates one unit content file. Errors go to the course report;
    the log shows the bank size per concept.
    ---
    Valida un archivo de contenido de unidad. Los errores van al
    informe del curso; el log muestra el tamaño del banco por concepto.
    """
    unit_id = unit.get("id")
    where_file = os.path.basename(path)
    _log("  Contenido %s" % path)
    try:
        with open(path, encoding="utf-8") as handle:
            content = json.load(handle)
    except (OSError, ValueError) as exc:
        report.error(where_file, "no se puede leer como JSON (%s)" % exc)
        return
    if content.get("schemaVersion") != SCHEMA_VERSION:
        report.error(where_file, "schemaVersion debe ser %d"
                     % SCHEMA_VERSION)
    if content.get("unitId") != unit_id:
        report.error(where_file, "unitId debe ser '%s'" % unit_id)
    if content.get("version") != version:
        report.error(where_file, "version no coincide con course.json")
    concept_ids = {c.get("id") for c in unit.get("concepts", [])
                   if isinstance(c, dict)}
    seen = set()
    per_concept = dict.fromkeys(concept_ids, 0)

    for index, item in enumerate(content.get("exercises", []), start=1):
        where = "%s.exercises[%d]" % (where_file, index)
        concept = _check_concept(report, item, where, concept_ids)
        if concept:
            _check_ids(report, item, where, concept, seen)
            per_concept[concept] = per_concept.get(concept, 0) + 1
        _require(report, item, "prompt", str, where)
        kind = _require(report, item, "type", str, where)
        if kind and kind not in EXERCISE_TYPES:
            report.error(where, "type no válido '%s'" % kind)
        elif kind == "choice":
            _check_choice(report, item, where)
        elif kind == "gap":
            prompt = item.get("prompt") or ""
            if prompt.count(GAP_MARK) != 1:
                report.error(where, "el enunciado debe tener un solo "
                             "hueco '%s'" % GAP_MARK)
            answers = _require(report, item, "answers", list, where)
            if answers:
                _check_text_list(report, answers, where + ".answers")
            _require(report, item, "explanation", str, where)

    for index, item in enumerate(content.get("comprehension", []),
                                 start=1):
        where = "%s.comprehension[%d]" % (where_file, index)
        item_id = _check_ids(report, item, where, unit_id, seen)
        _require(report, item, "title", str, where)
        kind = _require(report, item, "kind", str, where)
        if kind and kind not in COMPREHENSION_KINDS:
            report.error(where, "kind no válido '%s'" % kind)
        elif kind == "listening":
            for l_index, line in enumerate(
                    _require(report, item, "lines", list, where) or [],
                    start=1):
                l_where = "%s.lines[%d]" % (where, l_index)
                speaker = _require(report, line, "speaker", str, l_where)
                if speaker and speaker not in SPEAKERS:
                    report.error(l_where, "speaker debe ser A o B")
                _require(report, line, "text", str, l_where)
        elif kind == "reading":
            _require(report, item, "text", str, where)
        questions = _require(report, item, "questions", list, where) or []
        if questions and len(questions) < MIN_QUESTIONS:
            report.error(where, "al menos %d preguntas" % MIN_QUESTIONS)
        for q_index, question in enumerate(questions, start=1):
            q_where = "%s.questions[%d]" % (where, q_index)
            if item_id:
                _check_ids(report, question, q_where, item_id, seen)
            _check_concept(report, question, q_where, concept_ids)
            _require(report, question, "prompt", str, q_where)
            _check_choice(report, question, q_where)

    pairs = content.get("pairs", {})
    if not isinstance(pairs, dict):
        report.error(where_file, "pairs debe ser un objeto")
        pairs = {}
    for game, items in pairs.items():
        where = "%s.pairs.%s" % (where_file, game)
        if game not in PAIR_GAMES:
            report.error(where, "juego desconocido")
            continue
        # Una palabra puede tener varias parejas (lire: un livre, un
        # journal); el juego no pone en el tablero dos que choquen.
        # Solo se prohíbe la pareja repetida.
        # ---
        # A word may have several pairs; the game never puts two that
        # clash on the board. Only repeated pairs are forbidden.
        seen_pairs = set()
        for p_index, pair in enumerate(items or [], start=1):
            p_where = "%s[%d]" % (where, p_index)
            if not (isinstance(pair, list) and len(pair) == 2 and
                    all(isinstance(x, str) and x.strip() for x in pair)):
                report.error(p_where, "debe ser [izquierda, derecha]")
                continue
            key = tuple(x.strip().lower() for x in pair)
            if key in seen_pairs:
                report.error(p_where, "pareja repetida '%s'" % " / ".join(
                    key))
            seen_pairs.add(key)

    for index, item in enumerate(content.get("pronunciation", []),
                                 start=1):
        where = "%s.pronunciation[%d]" % (where_file, index)
        concept = _check_concept(report, item, where, concept_ids)
        if concept:
            _check_ids(report, item, where, concept, seen)
        _require(report, item, "sentence", str, where)

    for index, item in enumerate(content.get("writing", []), start=1):
        where = "%s.writing[%d]" % (where_file, index)
        _check_ids(report, item, where, unit_id, seen)
        _require(report, item, "prompt", str, where)
        low = _require(report, item, "minWords", int, where)
        high = _require(report, item, "maxWords", int, where)
        if low and high and low > high:
            report.error(where, "minWords mayor que maxWords")
        for concept in _require(report, item, "conceptIds", list,
                                where) or []:
            if concept not in concept_ids:
                report.error(where, "concepto desconocido '%s'" % concept)

    per_game = _check_quick_items(report, content.get("games", []),
                                  where_file, concept_ids, games, seen)

    counts = ", ".join("%s=%d" % (c.rsplit(".", 1)[-1], n)
                       for c, n in sorted(per_concept.items()))
    _log("    Ejercicios por concepto: %s" % counts)
    _log("    Comprensión: %d · parejas: %s · pronunciación: %d · "
         "redacción: %d" % (
             len(content.get("comprehension", [])),
             {g: len(v or []) for g, v in pairs.items()},
             len(content.get("pronunciation", [])),
             len(content.get("writing", []))))
    _log("    Juegos «Elige rápido»: %s" % (per_game or "ninguno"))


def _check_quick_items(report, items, where_file, concept_ids, games,
                       seen):
    """
    Checks the questions of the quick-choice games of a unit: known
    game and concept, 2 to 4 different options, the answer among them,
    and the text to say in listening games. Returns the count per game.
    ---
    Comprueba las preguntas de los juegos de elección rápida de una
    unidad: juego y concepto conocidos, de 2 a 4 opciones distintas, la
    respuesta entre ellas y el texto que se dice en los juegos de oído.
    Devuelve cuántas hay por juego.
    """
    per_game = {}
    if not isinstance(items, list):
        report.error(where_file, "games debe ser una lista")
        return per_game
    for index, item in enumerate(items, start=1):
        where = "%s.games[%d]" % (where_file, index)
        concept = _check_concept(report, item, where, concept_ids)
        if concept:
            _check_ids(report, item, where, concept, seen)
        game = _require(report, item, "game", str, where)
        if game and game not in games:
            report.error(where, "juego desconocido '%s'" % game)
        elif game:
            per_game[game] = per_game.get(game, 0) + 1
        _require(report, item, "prompt", str, where)
        for key in QUICK_OPTIONAL_TEXTS:
            value = item.get(key) if isinstance(item, dict) else None
            if value is not None and (not isinstance(value, str) or
                                      not value.strip()):
                report.error(where, "'%s' debe ser texto no vacío" % key)
        if game and games.get(game) == "listen":
            _require(report, item, "say", str, where)
        options = _require(report, item, "options", list, where) or []
        if options and not (QUICK_MIN_OPTIONS <= len(options) <=
                            QUICK_MAX_OPTIONS):
            report.error(where, "debe tener de %d a %d opciones"
                         % (QUICK_MIN_OPTIONS, QUICK_MAX_OPTIONS))
        _check_text_list(report, options, where + ".options")
        texts = [o.strip() for o in options if isinstance(o, str)]
        if len(set(texts)) != len(texts):
            report.error(where, "opciones repetidas")
        answer = _require(report, item, "answer", str, where)
        if answer and answer.strip() not in texts:
            report.error(where, "la respuesta no está entre las opciones")
    return per_game


def main(root):
    """
    Validates index.json and every course it lists. Exit code 0 only
    if there are no errors.
    ---
    Valida index.json y cada curso que enumera. Código de salida 0
    solo si no hay errores.
    """
    global _log_file
    _log_file = open(os.path.join(root, LOG_FILE_NAME), "a",
                     encoding="utf-8")
    _log("Inicio de la validación en %s" % os.path.abspath(root))
    reports = []
    index_report = Report("index.json")
    reports.append(index_report)
    try:
        with open(os.path.join(root, "index.json"), encoding="utf-8") as h:
            index = json.load(h)
    except (OSError, ValueError) as exc:
        index_report.error("index.json", "no se puede leer (%s)" % exc)
        index = {}

    if index and index.get("schemaVersion") != SCHEMA_VERSION:
        index_report.error("index.json",
                           "schemaVersion debe ser %d" % SCHEMA_VERSION)
    entries = _require(index_report, index, "courses", list,
                       "index.json") or []
    for entry_index, entry in enumerate(entries, start=1):
        where = "courses[%d]" % entry_index
        for key in ("id", "language", "level", "title", "path"):
            _require(index_report, entry, key, str, where)
        _require(index_report, entry, "version", int, where)
        if isinstance(entry, dict) and isinstance(entry.get("path"), str):
            reports.append(validate_course(
                os.path.join(root, entry["path"]), entry, root))

    total = sum(len(report.errors) for report in reports)
    _log_plain("")
    _log_plain("RESUMEN")
    for report in reports:
        _log_plain("  %s: %d errores" % (report.path, len(report.errors)))
    _log_plain("  Total: %d errores" % total)
    _log_file.close()
    return 0 if total == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
