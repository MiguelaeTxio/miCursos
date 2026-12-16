# miCursos

Repositorio público de **temarios de cursos de idiomas** para la app
Android [miA2F](https://github.com/MiguelaeTxio/miA2F). Solo contiene
contenido: ni código de la app ni datos personales de nadie.

Cada curso vive en su propia carpeta (`{idioma}/{nivel}/`). El
primero es **francés A2** (`fr/A2/`). La app descarga el curso, lo
guarda en el móvil y comprueba su versión; corregir o ampliar un
temario aquí no exige sacar una versión nueva de la app.

---

## Fuentes del temario de francés A2

El temario se ciñe al **Marco Común Europeo de Referencia para las
Lenguas (MCER)**, nivel A2. No se redacta de memoria: cada unidad del
curso indica de qué fuente sale lo que enseña.

| # | Fuente | Para qué se usa |
|---|---|---|
| 1 | Consejo de Europa, *Common European Framework of Reference for Languages: Learning, teaching, assessment — Companion volume*, Estrasburgo, 2020 (versión francesa: *Cadre européen commun de référence pour les langues — Volume complémentaire*). PDF: <https://rm.coe.int/16809ea0d4> | Objetivos «soy capaz de…» (`canDo`) de cada unidad: descriptores del nivel A2 por actividad comunicativa (comprensión, expresión e interacción oral y escrita, mediación). |
| 2 | Consejo de Europa, buscador oficial de descriptores del MCER: <https://www.coe.int/web/common-european-framework-reference-languages/cefr-descriptors-search> | Comprobar la redacción exacta y el nivel de cada descriptor citado. |
| 3 | Jean-Claude Beacco (dir.), Sylvie Lepage, Rémy Porquier y Patrick Riba, *Niveau A2 pour le français (utilisateur/apprenant élémentaire) niveau intermédiaire : un référentiel*, Conseil de l'Europe / Didier, París, 2008. Es la descripción oficial del nivel A2 para el francés dentro de las *Descriptions de niveaux de référence* (DNR) del Consejo de Europa. Capítulo 5 (inventario gramatical) consultado en <https://bop.fipf.org/wp-content/uploads/2017/03/refa343342.pdf> | Qué gramática, conectores y formas lingüísticas entran en el A2 de francés (tiempos verbales, pronombres, determinantes, negación, interrogación, marcadores de tiempo, conectores). Fija también lo que **no** se exige todavía en A2 (por ejemplo, el imparfait y el futuro solo para algunos verbos). |

| 4 | Jean-Thierry Le Bougnec y Marie-José Lopes, *Inspire 2* (A2), Hachette FLE, París, 2020: *Précis de phonétique* del libro del alumno. PDF: <https://inspire.hachettefle.fr/ressources/INSP2_LE_PDF/INSP2_precisphonetique.pdf> (`inspire2-2020`) | Puntos de pronunciación del A2 de francés (ritmo, liaison, encadenamiento, vocales y consonantes), porque el capítulo «Matière sonore» del referencial A2 (fuente 3) no está accesible en línea. El MCER (fuente 1) solo describe la inteligibilidad y la prosodia del A2, no una lista de sonidos. |

Si una unidad necesita una fuente distinta, se añade a esta tabla
antes de usarla.

### Fuentes de francés B1, B2, C1 y C2 (S7 de miA2F)

Los referenciales oficiales del Consejo de Europa para estos niveles
(Beacco y otros, *Niveau B1 pour le français*, Didier, 2011; *Niveau
B2 pour le français*, Didier, 2004; Riba, *Niveaux C1/C2 pour le
français*, Didier, 2016) no están accesibles en línea. Se usan estas
fuentes, que sí lo están y se basan en ellos:

| # | Fuente | Para qué se usa |
|---|---|---|
| 5 | Eaquals y CIEP (hoy France Éducation international), *Inventaire linguistique des contenus clés des niveaux du CECRL*, 2015, anexo E (contenidos clave por nivel, B1 a C1), citado por el Consejo de Europa entre sus documentos del MCER. PDF: <https://www.eaquals.org/wp-content/uploads/Inventaire_ONLINE_full.pdf> (`eaquals-ciep-2015`) | Gramática, discurso, funciones y temas de vocabulario de B1, B2 y C1. |
| 6 | EOI Talavera de la Reina (Castilla-La Mancha), *Programación del departamento de francés 2025-2026*, nivel Avanzado C2, que desarrolla el currículo oficial de las Escuelas Oficiales de Idiomas. PDF: <https://eoi-talavera.centros.castillalamancha.es/sites/eoi-talavera.centros.castillalamancha.es/files/documentos/programacion_frances_25_26.pdf> (`eoi-talavera-2025`) | Contenidos sintácticos, léxicos y fonéticos del C2 (el inventario de la fuente 5 llega hasta C1). |
| 7 | Teresa Tomatti, *Écrire comme on parle. Précis d'initiation à la transcription phonétique*, Universidad Nacional de La Plata (Libros de Cátedra). PDF: <https://libros.unlp.edu.ar/index.php/unlp/catalog/download/2796/7889/12401-1> (`tomatti-unlp`) | Puntos de pronunciación de B1 en adelante (e caduca, liaison, semiconsonantes, consonantes). |

Los objetivos «soy capaz de…» siguen saliendo de la fuente 1.

---

## Formato de los archivos (versión 1)

### `index.json` (raíz)

Lista de cursos disponibles. La app lo lee primero.

```json
{
  "schemaVersion": 1,
  "courses": [
    {
      "id": "fr-a2",
      "language": "fr",
      "level": "A2",
      "title": "Francés A2 (MCER)",
      "path": "fr/A2/course.json",
      "version": 3
    }
  ]
}
```

- `version` es la versión del temario de ese curso. Se sube en uno
  cada vez que cambia su `course.json`; la app la compara con la que
  tiene guardada para saber si debe descargarlo de nuevo.

### `course.json` (uno por curso)

```json
{
  "schemaVersion": 1,
  "id": "fr-a2",
  "language": "fr",
  "instructionLanguage": "es",
  "level": "A2",
  "version": 3,
  "title": "Francés A2 (MCER)",
  "teaching": {
    "languageName": "francés",
    "voiceLocale": "fr-FR",
    "examReference": "el DELF A2",
    "comprehensionQuestionsIn": "target"
  },
  "sources": [
    { "id": "beacco-a2-2008", "title": "Niveau A2 pour le français…", "url": "…" }
  ],
  "units": [
    {
      "id": "fr-a2.u01",
      "number": 1,
      "title": "…",
      "canDo": [
        { "text": "Puedo…", "sourceId": "cefr-cv-2020" }
      ],
      "concepts": [
        {
          "id": "fr-a2.u01.passe-compose-etre",
          "type": "grammar",
          "title": "Passé composé con être",
          "explanation": "Explicación breve en castellano.",
          "examples": ["Nous sommes allés au cinéma."],
          "sourceIds": ["beacco-a2-2008"]
        }
      ]
    }
  ]
}
```

| Campo | Regla |
|---|---|
| `language` | Código ISO 639-1 del idioma que se aprende (`fr`, `en`, `de`…). |
| `level` | Nivel del MCER (`A1`, `A2`, `B1`…). |
| `instructionLanguage` | Idioma de las explicaciones. Siempre `es`: la app está en castellano. |
| `teaching` | Ficha didáctica, opcional (ver abajo). |
| `sources[]` | Fuentes del curso; cada `id` es único. `url` es opcional. |
| `units[].id` | Empieza por el `id` del curso más un punto. Único. |
| `units[].number` | Correlativo desde 1, en orden de estudio. |
| `units[].canDo[]` | Objetivos «soy capaz de…» en castellano, cada uno con la fuente (`sourceId`) de la que sale. |
| `concepts[].id` | Empieza por el `id` de su unidad más un punto. Único en todo el curso. |
| `concepts[].type` | `grammar`, `vocabulary`, `communication` o `phonetics`. |
| `concepts[].explanation` | En castellano, breve; la desarrolla la profesora en las sesiones. |
| `concepts[].examples[]` | Frases en el idioma del curso, al menos una. |
| `concepts[].sourceIds[]` | Fuentes del concepto; deben existir en `sources`. |

**Los identificadores son permanentes.** El progreso de los alumnos
apunta a ellos, así que una vez publicado un `id` no se renombra ni se
reutiliza para otra cosa: si un concepto cambia de sentido, se crea
uno nuevo.

### `teaching` (ficha didáctica, opcional)

Lo que cambia con el idioma y el nivel y la app no puede deducir del
código de idioma. Todos los campos son opcionales; lo que falte se
deduce como dice la tabla.

| Campo | Para qué | Si falta |
|---|---|---|
| `languageName` | Nombre del idioma en castellano, en minúscula, para las instrucciones a Gemini y los textos de la app («francés»). | El nombre que da Android para `language` («inglés», «alemán»…). |
| `voiceLocale` | Voz del móvil que lee diálogos y frases modelo (`fr-FR`, `en-GB`, `pt-BR`…). | `language` tal cual (la voz por defecto de ese idioma). |
| `examReference` | Examen oficial que se toma como modelo, tal como se diría en una frase («el DELF A2», «el Cambridge A2 Key»). | «el examen oficial de nivel {level}». |
| `comprehensionQuestionsIn` | `target`: preguntas y respuestas de comprensión (Escuchar, Leer) en el idioma del curso, como en su examen oficial; las faltas de idioma se señalan como leves y no cuentan. `instruction`: en castellano. | `target`. |

### `content` y archivos de contenido por unidad (hito H15 de miA2F)

Para que la app no tenga que pedir a Gemini cada ejercicio, el
contenido se escribe una vez, se revisa y queda fijo aquí. `course.json`
lista un archivo por unidad (campo opcional `content`):

```json
"content": [
  {"unitId": "fr-a2.u01", "path": "fr/A2/content/u01.json", "version": 1}
]
```

Cada archivo (`schemaVersion` 1) lleva `unitId`, `version` (la misma
que su entrada; se sube al cambiar el archivo para que la app lo baje
de nuevo) y estas listas, todas opcionales:

| Lista | Contenido |
|---|---|
| `exercises` | Banco de ejercicios de la unidad. Cada uno: `id` (prefijo: su concepto), `conceptId`, `type` y `prompt` (enunciado en castellano, con las frases en el idioma del curso). `choice`: `options`, exactamente 4, una con `"correct": true`; cada incorrecta con `why`, la explicación en castellano de por qué no vale. `gap`: el `prompt` lleva un solo hueco `___`; `answers`, las respuestas aceptadas; `explanation`, por qué es esa. |
| `comprehension` | Textos de Escuchar (`kind`: `listening`, `lines` con `speaker` A o B y `text`; los lee la voz del móvil) y Leer (`reading`, `text`). `id` con prefijo de la unidad, `title` y al menos 3 `questions`, cada una de 4 opciones como `choice`, con `id` (prefijo: el texto), `conceptId` y `prompt`. |
| `pairs` | Diccionarios de los juegos de parejas: `related` (verbo, sustantivo), `bilingual` (castellano, idioma del curso), `participles` (infinitivo, participio), `feminine` (masculino, femenino) y `opposites` (palabra, su contrario). Cada pareja es `[izquierda, derecha]`; una palabra puede tener varias parejas y el juego no pone en el tablero dos que choquen. |
| `pronunciation` | Frases para la práctica de pronunciación: `id` (prefijo: su concepto), `conceptId`, `sentence`. |
| `writing` | Tareas de redacción (las corrige Gemini): `id` con prefijo de la unidad, `prompt`, `minWords`, `maxWords`, `conceptIds`; `"exam": true` en las del examen de la unidad. |
| `games` | Preguntas de los juegos «Elige rápido» (ver abajo): `id` (prefijo: su concepto), `game` (id del juego en el catálogo `games` de `course.json`), `conceptId`, `prompt` (puede llevar un hueco `___`), `options` (de 2 a 4 textos distintos), `answer` (uno de ellos) y, opcionales, `hint` (línea corta encima del enunciado, p. ej. el infinitivo o la traducción), `say` (lo dice la voz del móvil; obligatorio en los juegos de oído) y `why` (por qué es esa respuesta; sale en «Para repasar»). |

### `games` (juegos «Elige rápido», S7 de miA2F)

`course.json` puede llevar un catálogo de juegos de elección rápida:

```json
"games": [
  {"id": "conjugue", "title": "Conjuga al vuelo", "icon": "🔁",
   "description": "Sale un sujeto con un infinitivo y eliges la forma",
   "pace": "quick"}
]
```

| Campo | Regla |
|---|---|
| `id` | Único en el curso. Las preguntas lo citan en su campo `game`. |
| `title`, `icon`, `description` | Ficha del juego en la pantalla de Juegos y su presentación. |
| `pace` | `quick` (respuesta corta, por defecto), `read` (hay que leer una frase entera) o `listen` (juego de oído: la voz del móvil dice `say` y el enunciado se ve al contestar). |

Las preguntas van en la lista `games` de cada unidad, así un juego
solo usa lo que el alumno ya ha alcanzado. La app pide al menos 12
preguntas para abrir un juego. Además de estos, la app tiene
«Contrarreloj», que juega los ejercicios `choice` del banco y no
necesita nada aquí.

**Tamaño del banco:** del orden de 40 ejercicios por concepto (salvo
los de fonética, que se practican con la pronunciación), para que no
resulte repetitivo. El validador muestra en el log cuántos tiene cada
concepto.

---

## Dar de alta un curso nuevo

La app ya está preparada para varios cursos (hito H14 de miA2F): un
curso nuevo no exige tocar su código.

1. Crear `{idioma}/{nivel}/course.json` con el formato de arriba: `id`
   del tipo `{idioma}-{nivel}` en minúscula (`fr-b1`, `en-a2`), todos
   los identificadores con ese prefijo, y su ficha `teaching`.
   Y su contenido por unidad (`content/uNN.json`): banco de ejercicios,
   comprensión, diccionarios, pronunciación y redacción.
2. Añadir sus fuentes a la tabla de fuentes de este README (cada
   idioma y nivel tiene su referencial propio; no se copia el del
   francés A2).
3. Añadir su entrada a `index.json` con la misma `version` que su
   `course.json`.
4. Pasar el validador (sección siguiente) y commitear.

En la app aparece en **Ajustes → Curso**. Cada curso lleva su propio
progreso, también en la copia de Drive; cambiar de curso no borra
nada.

Lo que **no** viaja con el curso y sigue siendo de la app: los juegos
con datos propios de un idioma («Être o avoir» y «Concordancias» solo
salen en cursos de francés). Los juegos de parejas usan los
diccionarios `pairs` (o Gemini si faltan) y los «Elige rápido», el
catálogo `games`: sirven para cualquier idioma.

### Validación

Antes de cada commit que toque un curso:

```bash
python3 tools/validate_course.py
```

Comprueba el formato de `index.json` y de cada `course.json`, que los
identificadores sean únicos y tengan el prefijo correcto, que las
unidades estén numeradas desde 1 y que toda fuente citada exista. Deja
además su salida en `validate_course.log`, que no se versiona.
