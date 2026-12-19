# Traductor de Markdown AI-Powered

🌍 [Francés](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README.md) | [Inglés](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-en.md) | [Español](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-es.md) | [Chino](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-zh.md) | [Alemán](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-de.md) | [Japonés](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-ja.md) | [Coreano](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-ko.md) | [Árabe](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-ar.md) | [Hindi](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-hi.md) | [Italiano](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-it.md) | [Neerlandés](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-nl.md) | [Polaco](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-pl.md) | [Portugués](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-pt.md) | [Rumano](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-ro.md) | [Sueco](https://github.com/jls42/ai-powered-markdown-translator/blob/main/README-sv.md)

<h4 align="center">📊 Calidad del código</h4>

<p align="center">
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=alert_status" alt="Estado del control de calidad"></a>
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=security_rating" alt="Calificación de seguridad"></a>
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=reliability_rating" alt="Calificación de fiabilidad"></a>
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=sqale_rating" alt="Calificación de mantenibilidad"></a>
</p>
<p align="center">
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=coverage" alt="Cobertura"></a>
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=vulnerabilities" alt="Vulnerabilidades"></a>
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=bugs" alt="Bugs"></a>
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=code_smells" alt="Code Smells"></a>
</p>
<p align="center">
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=duplicated_lines_density" alt="Líneas duplicadas (%)"></a>
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=sqale_index" alt="Deuda técnica"></a>
  <a href="https://sonarcloud.io/summary/new_code?id=jls42_ai-powered-markdown-translator"><img src="https://sonarcloud.io/api/project_badges/measure?project=jls42_ai-powered-markdown-translator&metric=ncloc" alt="Líneas de código"></a>
</p>
<p align="center">
  <a href="https://app.codacy.com/gh/jls42/ai-powered-markdown-translator/dashboard?utm_source=gh&utm_medium=referral&utm_content=&utm_campaign=Badge_grade"><img src="https://app.codacy.com/project/badge/Grade/ae3e86bcb20643308c5eb5e1380e3b3c" alt="Insignia de Codacy"></a>
  <a href="https://www.codefactor.io/repository/github/jls42/ai-powered-markdown-translator"><img src="https://www.codefactor.io/repository/github/jls42/ai-powered-markdown-translator/badge" alt="CodeFactor"></a>
</p>

Traduce archivos Markdown de un idioma a otro preservando la
estructura: bloques de código, código en línea, URL, anclas, tablas y front
matter. Once formas de llamar a un modelo —cinco API, cuatro suscripciones sin
facturación por uso, dos enrutadores— y una medición publicada de lo que cada
modelo conserva realmente.

## En pocas palabras

- **Once vías de provider**: API de OpenAI, Mistral, Claude, Gemini y Grok;
  suscripciones a ChatGPT (Codex), Grok, Google (Antigravity) y Claude (Claude
  Code) sin facturación por uso; enrutadores OpenCode (open source, gratuito o local) y OpenRouter
  (más de 400 modelos).
- **Ningún error por un token perdido**: los bloques de código, el código en línea,
  las URL, las anclas y las citas se sustituyen por tokens antes de la llamada y
  se verifican al recibir la respuesta. Si falta uno, el archivo no se escribe.
- **Documentos largos**: segmentación según la ventana del modelo.
- **Números con el formato del idioma**: `120 000` y `1,5` se convierten en `120,000`
  y `1.5` en inglés, `1,20,000` y `1.5` en hindi, también en las tablas. Es
  una instrucción que se da al modelo y que ningún control verifica al recibir la respuesta.
- **Modo `--news`**: citas en inglés protegidas y banderas gestionadas por
  idioma, para los artículos de seguimiento informativo.
- **Modo `--eco`**: modelos rápidos y más baratos.
- **Nota de traducción** opcional, al principio, al final o en ambos sitios.

## Instalación

```bash
pip install ai-powered-markdown-translator     # ou : pipx install ai-powered-markdown-translator
aipmt --help                                   # ou : python -m aipmt --help
```

Python 3.11 o posterior. Para instalar desde el repositorio, consulta
[Contribuir](#contribuir).

## Configuración

Las claves se leen en tres ubicaciones, de mayor a menor prioridad; cada una
solo completa lo que la anterior deja vacío.

|     | Dónde                                            | Para qué                             |
| --- | --------------------------------------------- | ------------------------------------- |
| 1   | Variables de entorno                     | CI, contenedores, anulación puntual |
| 2   | `.env` del directorio actual (o de un directorio superior) | una clave específica de un proyecto            |
| 3   | `~/.config/aipmt/.env`                        | se configura una vez y sirve en todas partes       |

```bash
mkdir -p ~/.config/aipmt
cat > ~/.config/aipmt/.env <<'EOF'
OPENAI_API_KEY=votre-clé-api-openai
XAI_API_KEY=votre-clé-api-xai
MISTRAL_API_KEY=votre-clé-api-mistral
ANTHROPIC_API_KEY=votre-clé-api-anthropic
GOOGLE_API_KEY=votre-clé-api-google
OPENROUTER_API_KEY=votre-clé-api-openrouter
EOF
chmod 600 ~/.config/aipmt/.env
```

Se acepta `GEMINI_API_KEY` en lugar de `GOOGLE_API_KEY`. El archivo
de usuario sigue `XDG_CONFIG_HOME` (solo rutas absolutas) y `%APPDATA%`
en Windows. Sin clave, el comando enumera las tres ubicaciones.

**El `.env` de un proyecto no puede redirigir las llamadas ni elegir el programa
que se ejecuta.** Proporciona claves, nunca un destino ni un binario: toda
variable en `_BASE_URL`, `_API_BASE`, `_ENDPOINT` o `_BIN` (`CODEX_BIN`,
`GROK_BIN`, `OPENCODE_BIN`, `AGY_BIN`), `GROK_HOME`, los proxies (`HTTP_PROXY`,
`HTTPS_PROXY`, `ALL_PROXY`), los almacenes de certificados (`SSL_CERT_FILE`,
`SSL_CERT_DIR`, `REQUESTS_CA_BUNDLE`, `CURL_CA_BUNDLE`) y `XDG_CONFIG_HOME` /
`APPDATA` se ignoran en él, con una advertencia. Un repositorio clonado no debe
poder desviar tu clave ni hacer que ejecutes su propio programa en la
primera traducción. Este archivo también se lee sin interpolación:
`NOM=${OPENAI_API_KEY}` no copia la clave en él. Define estas variables en
el entorno o en `~/.config/aipmt/.env`.

Variables opcionales: `XAI_BASE_URL` (por defecto `https://api.x.ai/v1`),
`CLAUDE_TIMEOUT` (segundos por llamada, por defecto 900), `CODEX_BIN`, `CODEX_TIMEOUT`
(por defecto 600), `GROK_BIN`, `GROK_HOME` (por defecto `~/.grok`), `GROK_TIMEOUT`
(por defecto 900), `GROK_TRANSLATE_SANDBOX`, `AGY_BIN`, `AGY_TIMEOUT` (por defecto 900),
`OPENCODE_BIN`, `OPENCODE_TIMEOUT` (por defecto 600), `OPENROUTER_BASE_URL`
(requiere `https://`), `OPENROUTER_TIMEOUT` (por defecto 900),
`OPENROUTER_PREFLIGHT_TIMEOUT` (por defecto 30). Cada una se detalla en la
sección de su provider.

## Primeros pasos

```bash
# un fichier
aipmt --file document.md --target_dir out/ --source_lang fr --target_lang en

# un répertoire
aipmt --source_dir content/fr --target_dir content/en --source_lang fr --target_lang en

# un autre provider
aipmt --use_gemini --file document.md --target_dir out/ --target_lang ja
```

`document.md` traducido al español produce `document-es.md` en `--target_dir`;
con `--include_model`, `document-es-gpt-6.1-terra.md`. La extensión siempre pasa a ser
`.md` —`article.mdx` produce `article-en.md`— salvo con
`--keep_filename`, que conserva el nombre original. Una traducción ya existente
se omite sin `--force`.

Códigos de salida: `0` si todo se ha completado o se ha omitido, `1` si queda algún archivo
fallido (lista en la salida de error), `2` si el problema está en la configuración.
Un archivo fallido nunca se escribe, incluso si falla la propia escritura:
el contenido se escribe en un archivo contiguo y luego se renombra. Basta con volver a ejecutarlo.

## Qué modelo elegir

Medido con dos documentos reales, traducidos a los mismos catorce idiomas por
cada modelo. **La cifra es el número de idiomas, de catorce, en los que la
traducción se escribe y nada difiere del original.**

| Modelo                | Cómo acceder                 | Artículo de seguimiento informativo denso | Este README    | Qué difiere y en cuántos idiomas                                                                                                                          |
| --------------------- | --------------------------------- | ----------------------- | ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Gemini 3.8 Flash**  | suscripción a Google (Antigravity)   | ✅ 14/14                | ✅ 14/14     | nada, en ninguno de los dos documentos                                                                                                                                 |
| **Claude Sonnet 5.5** | clave API de Anthropic                 | ✅ 14/14                | ✅ 14/14     | nada, en ninguno de los dos documentos                                                                                                                                 |
| **Gemini 3.7 Flash**  | clave API de Google                    | ✅ 14/14                | ⚠️ 13/14     | 1 idioma de 14: una palabra más en negrita (ja)                                                                                                                      |
| **Gemini 3.7 Flash**  | suscripción a Google (Antigravity)   | ✅ 14/14                | ⚠️ 13/14     | 1 idioma de 14: una palabra menos en negrita (ko)                                                                                                                     |
| **GPT-5.6 Sol**       | suscripción a ChatGPT o clave de OpenAI | ✅ 14/14                | ⚠️ 12/14     | 2 idiomas de 14: una palabra menos en negrita (ar, ja)                                                                                                                |
| **GLM-5.2**           | clave de OpenRouter                    | ✅ 14/14                | ⚠️ 11/14     | 3 idiomas de 14: una palabra menos en negrita (hi, ja, ko)                                                                                                            |
| Claude Sonnet 5       | suscripción a Claude (Claude Code)   | ⚠️ 13/14                | ⚠️ 13/14     | 1 idioma de 14 en el artículo: una palabra más en negrita (zh); 1 en este README: una fila de tabla pegada a la anterior, oculta al visualizarla (ar)            |
| Claude Haiku 4.5      | suscripción a Claude (Claude Code)   | ⚠️ 11/14                | ✅ 14/14     | 3 idiomas en el artículo: un título de sección pasado al nivel 1 (en, pl, ro); en este README, nada para el comparador, pero los enlaces internos están duplicados en inglés |
| Claude Sonnet 5       | clave API de Anthropic                 | ⚠️ 11/14                | ⚠️ 12/14     | 3 idiomas en el artículo: aparece un bloque de código (es, de, hi); 2 en este README: un enlace sin su marcado (sv), una palabra en negrita (zh)                              |
| Claude Haiku 4.5      | clave API de Anthropic                 | ⚠️ 7/14                 | ✅ 14/14     | 7 idiomas en el artículo: un título de sección pasado al nivel 1 —en japonés, se quedó en francés—; nada en este README                                              |
| Claude Haiku 5.5      | clave API de Anthropic                 | ⚠️ 11/14                | ❌ 12/14     | 3 idiomas en el artículo: un título de sección cambia de nivel o se duplica (ja, ko, zh); en este README, 2 idiomas rechazados por pérdida de código en línea (ar, hi)    |
| Qwen 3.7 Flash        | clave de OpenRouter                    | ❌ 8/14                 | ⚠️ 10/14     | 1 idioma rechazado en el artículo, otros 5 presentan diferencias; en este README, unas cuarenta palabras puestas en `code` (ar)                                                    |
| Grok 4.6              | suscripción a Grok                   | ❌ 8/14                 | sin evaluar     | 5 idiomas rechazados de 14 por no devolver código en línea y URL; el neerlandés difiere en todo                                                               |
| GPT-OSS 20B           | modelo local (Ollama)             | ❌ 7/14                 | sin volver a medir | 4 idiomas rechazados de 14: el modelo dejaba pasajes en francés y el control los detuvo                                                                  |
| MiMo v2.5 (gratuito)   | OpenCode Zen, sin cuenta         | ❌ 11/14                | sin volver a medir | 1 idioma rechazado; una sección perdida en polaco                                                                                                                  |
| Mistral Large         | clave API de Mistral                   | ❌ 5/14                 | ❌ 1/14      | **desaparece una sección entera**: 1 idioma en el artículo (hi), 3 en este README (ar, hi, ko) —y 3 idiomas rechazados en el artículo—                                |
| DeepSeek V4 Flash     | clave de OpenRouter                    | ❌ 3/14                 | sin volver a medir | 10 idiomas rechazados de 14; 37 minutos por idioma                                                                                                                 |
| Claude Opus 5.5       | suscripción a Claude (Claude Code)   | ❌ 0/14                 | ✅ 14/14     | el artículo rechazado en los 14 idiomas por las salvaguardas de Opus debido a una noticia breve de biología; nada en este README                                               |

|     | Qué significa el símbolo                                                                                                                                                                                 |
| --- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ✅  | los catorce idiomas traducidos y nada difiere del original                                                                                                                                       |
| ⚠️  | los catorce idiomas traducidos; lo que difiere es el **marcado** —una palabra en negrita, un `code`, un enlace que pierde sus corchetes—. No falta ningún texto, ninguna URL, ningún bloque de código ni ninguna sección |
| ❌  | al menos un idioma no se ha podido traducir —el archivo se rechaza y no se escribe— **o** falta contenido en un archivo escrito                                                                      |

Qué conviene recordar:

- **Una traducción rechazada no es una traducción dañada.** Cuando falta un token
  en la respuesta, el archivo no se escribe y el idioma cuenta como
  rechazado. Es lo que le ocurre a Grok con el artículo: cuatro fragmentos de código en línea y
  tres URL perdidos desde el primer segmento, en las cinco escrituras no latinas.
- **Un modelo puede rechazar un documento entero por una sola frase.** Opus 5.5
  traduce este README sin ninguna diferencia, pero ningún artículo de seguimiento informativo: sus
  salvaguardas detienen la respuesta en una noticia breve de biología. El archivo no se
  escribe y aipmt explica por qué.
- **Esta red de seguridad no cubre los títulos, las tablas, el front matter ni el
  texto.** Un modelo que elimina una sección devuelve un archivo que la herramienta escribe
  sin rechistar: es el caso de Mistral. Estos elementos no se pueden
  sustituir por un token y los controles actuales no los verifican;
  `scripts/compare_structure.py` detecta una sección perdida, pero a posteriori.
- **El modelo de la primera fila ya no está disponible en la suscripción a Google.**
  Antigravity retiró Gemini 3.8 Flash el 19 de diciembre y
  `--use_antigravity` pasa a Gemini Helium, medido en este README solo en japonés
  e hindi: siete traducciones de siete sin diferencias. La fila sigue siendo
  una medición fechada, no el modelo predeterminado actual.
- **Grok no tiene puntuación en este README**: su sesión CLI caducó después de doce
  idiomas, once de ellos sin diferencias. Una campaña interrumpida no se puntúa.
- **La densidad del documento importa más que el idioma.** Grok funciona bien con
  README corrientes y falla con un artículo cargado de enlaces, incluso en
  neerlandés.

Fechas y documentos: la columna «Este README» se midió el 9 de septiembre de 2026
sobre una revisión fija de este archivo (785 líneas, 285 fragmentos de código en línea, 89 filas
de tabla), modificada desde entonces —salvo las filas de Antigravity y Claude Code,
medidas el 26 de septiembre sobre la revisión publicada con la 1.14.0, más corta
(600 líneas, 257 fragmentos de código en línea, 85 filas de tabla), y las filas de Claude
Sonnet 5.5, Haiku 5.5 y Haiku 4.5 mediante la API, medidas el 18 de octubre sobre la
misma revisión—. La columna «Artículo de seguimiento informativo denso» procede de la campaña de los
días 4 y 5 de septiembre sobre un artículo de 589 líneas, salvo la fila de Grok, medida de nuevo el
9 de septiembre sobre otra edición del mismo seguimiento informativo, las filas de Antigravity y
Claude Code, medidas el 26 de septiembre sobre el mismo artículo, y esas tres filas
de Claude, el 18 de octubre. Las tablas completas, las duraciones y el protocolo están
en [Mediciones detalladas](#mediciones-detalladas).
## Todas las opciones

| Opción                   | Descripción                                                                                                   |
| ------------------------ | ------------------------------------------------------------------------------------------------------------- |
| `--file`                 | Archivo Markdown único que se va a traducir (alternativa a `--source_dir`)                                             |
| `--source_dir`           | Directorio de origen que contiene los archivos Markdown (por defecto: `content/posts`)                                   |
| `--target_dir`           | Directorio de salida para los archivos traducidos (por defecto: `traductions_en`)                                    |
| `--source_lang`          | Idioma de origen (por defecto: `fr`)                                                                                  |
| `--target_lang`          | Idioma de destino (por defecto: `en`)                                                                                   |
| `--model`                | Modelo específico que se va a utilizar                                                                                  |
| `--eco`                  | Utilizar los modelos económicos                                                                              |
| `--use_mistral`          | Utilizar la API de Mistral AI                                                                                     |
| `--use_claude`           | Utilizar la API de Claude                                                                                         |
| `--use_gemini`           | Utilizar la API de Gemini                                                                                         |
| `--use_grok`             | Utilizar la API de xAI (Grok) — requiere `XAI_API_KEY`                                                           |
| `--use_codex`            | Utilizar el CLI Codex con la cuota de la suscripción a ChatGPT                                                    |
| `--use_grok_cli`         | Utilizar el CLI Grok con la cuota de la suscripción a Grok                                                        |
| `--use_antigravity`      | Utilizar el CLI Antigravity (`agy`) con la cuota de la suscripción a Google AI Pro o Ultra                       |
| `--use_claude_code`      | Utilizar el CLI Claude Code (`claude -p`) con la cuota de la suscripción a Claude Pro o Max                      |
| `--use_opencode`         | Utilizar OpenCode (open source) con el proveedor configurado en OpenCode; requiere `--model provider/modèle` |
| `--use_openrouter`       | Utilizar OpenRouter — requiere `OPENROUTER_API_KEY` y `--model fournisseur/modèle`                          |
| `--force`                | Forzar una nueva traducción                                                                                       |
| `--keep_filename`        | Conservar el nombre del archivo original                                                                          |
| `--news`                 | Modo noticias: protege las citas en EN y gestiona las banderas por idioma                                      |
| `--add_translation_note` | Añadir una nota de traducción                                                                                |
| `--note_position`        | Posición de la nota: `top`, `bottom` (por defecto) o `both`                                                     |
| `--note_format`          | Formato de la nota: `legacy` (por defecto, párrafo en negrita) o `marker`                                            |
| `--include_model`        | Incluir el nombre del modelo en el archivo de salida                                                            |
| `--reasoning_effort`     | Esfuerzo de razonamiento de GPT-5.x: `none`/`low`/`medium`/`high`/`xhigh`                                         |

Los nueve flags `--use_*` son mutuamente excluyentes: combinar dos se
rechaza.

## Providers

### Mediante API: OpenAI, Mistral, Claude, Gemini, Grok

```bash
aipmt --source_dir content/fr --target_dir content/en --target_lang en             # OpenAI, défaut
aipmt --use_mistral --source_dir content/fr --target_dir content/es --target_lang es
aipmt --use_claude  --source_dir content/fr --target_dir content/de --target_lang de
aipmt --use_gemini  --source_dir content/fr --target_dir content/ja --target_lang ja
aipmt --use_grok    --source_dir content/fr --target_dir content/pt --target_lang pt
```

`--eco` cambia al nivel económico de cada proveedor.

| Provider    | Calidad (por defecto)                                                     | Económico (`--eco`)      |
| ----------- | -------------------------------------------------------------------- | ------------------------- |
| OpenAI      | `gpt-6.1-terra`                                                      | `gpt-6-luna`              |
| Claude      | `claude-sonnet-5-5`                                                  | `claude-haiku-5-5`        |
| Mistral     | `mistral-large-latest`                                               | `mistral-small-latest`    |
| Gemini      | `gemini-4-hydrogen`                                                  | `gemini-3.1-flash-lite`   |
| Codex       | `gpt-6.1-sol` (también `gpt-5.6-sol`, `terra` y `luna` mediante `--model`) | `gpt-5.6-luna`            |
| Grok API    | `grok-4.7`                                                           | `grok-4.3`                |
| Grok CLI    | `grok-4.7`                                                           | igual — `--eco` sin efecto |
| Antigravity | `gemini-helium-medium`                                               | `gemini-helium-low`       |
| Claude Code | `sonnet`, esfuerzo `low`                                               | igual — `--eco` sin efecto |
| OpenCode    | `--model provider/modèle` obligatorio                                | igual — `--eco` sin efecto |
| OpenRouter  | `--model fournisseur/modèle` obligatorio                             | igual — `--eco` sin efecto |

Los valores por defecto siguen la última generación de cada proveedor, evaluada
antes de adoptarla: GPT-6 en OpenAI, Gemini 4 Hydrogen en Google,
Grok 4.7 en xAI desde la 1.19.0. Los modelos anteriores siguen aceptándose
mediante `--model` (`gpt-5.6-terra`, `gemini-3.8-flash`, `grok-4.6`…), al igual que
Gemini 4 Argon y Carbon, la gama alta de Google. aipmt ajusta por sí mismo
el esfuerzo de razonamiento de los GPT y los Grok, desactivado en `--eco`, y
`--reasoning_effort` lo fuerza; un Gemini siempre recibe el nivel más
bajo que admite.
Un fallo transitorio de la API de Gemini (503, 429, tiempo de espera agotado) provoca
hasta tres reintentos de la llamada, tras 10, 20 y 40 segundos. Un intento
sin respuesta se abandona al cabo de 5 minutos y se vuelve a intentar del
mismo modo: un servidor que no responde hace fallar el segmento en unos veinte minutos
como máximo, en lugar de bloquearlo indefinidamente.

### Con la suscripción a ChatGPT: `--use_codex`

Controla el CLI Codex oficial: la traducción se descuenta de la cuota de
la suscripción a ChatGPT, sin clave API ni facturación por uso.

```bash
pip install openai-codex-cli-bin   # package officiel OpenAI (~250 Mo), ou : npm install -g @openai/codex
codex login
aipmt --use_codex --eco --file README.md --target_dir . --target_lang it
```

- El binario se busca en `CODEX_BIN`, después en `PATH` y luego en el package
  `openai-codex-cli-bin`. `~/.codex/auth.json` nunca se lee.
- `OPENAI_API_KEY` y `CODEX_API_KEY` se eliminan del entorno del
  subproceso: la presencia de una clave nunca provoca el cambio a la API.
- Cada segmento consume al menos un «mensaje» de la ventana de 5 horas — dos
  si su validación falla y se vuelve a intentar. OpenAI anuncia, como
  estimación, 250-2.000 mensajes/5 h para `gpt-5.6-luna` (`--eco`) y
  10-100 para `gpt-5.6-sol` en un plan Plus.
- `--model gpt-5.6-sol`, el valor por defecto hasta la 1.16.3, `--model gpt-5.6-terra`
  y `--model gpt-5.6-luna` también utilizan la suscripción.
- Un 429 del servidor no hace perder el archivo: Codex se reconecta solo,
  aipmt espera a que termine el turno y, si el 429 persiste, el segmento
  se vuelve a intentar tras 30 y 60 segundos. Un modelo al que la cuenta no tiene acceso devuelve un 400 «el modelo
  no es compatible al utilizar Codex con una cuenta de ChatGPT».
- Más lento que una API, y la diferencia aumenta con el documento: en este README,
  una mediana de 6 min 46 s por idioma con `gpt-5.6-sol`, frente a 36 s con
  `gemini-3.7-flash`.
- Se rechaza en CI (`CI` o `GITHUB_ACTIONS` definido): la suscripción se autentica
  mediante un archivo de sesión personal, que no debe estar en un runner
  compartido.
- Variables: `CODEX_BIN`, `CODEX_TIMEOUT` (segundos por segmento, por defecto 600).

### Con la suscripción a Grok: `--use_grok_cli`

El mismo principio con el CLI oficial Grok Build, con la suscripción a SuperGrok o
X Premium+.

```bash
curl -fsSL https://x.ai/cli/install.sh | bash
grok login                                      # ou : grok login --device-code
aipmt --use_grok_cli --file README.md --target_dir . --target_lang pl
```

- **Aislamiento más débil que el de Codex.** El sandbox del sistema operativo de Grok no se aplica
  en muchos equipos Linux recientes (AppArmor, sockets del runtime de
  contenedores), y un perfil que no puede aplicarse arranca sin aislamiento y
  sin avisar. Por ello, el script no solicita ningún perfil por defecto, lo anuncia y
  se apoya en las reglas `--deny` del CLI, incluido el catch-all `*` — la única
  capa que se niega a arrancar en lugar de retirar la protección sin
  avisar. `GROK_TRANSLATE_SANDBOX=read-only` exige el sandbox del sistema operativo, y el arranque
  falla si la máquina no puede aplicarlo.
- La cuota es semanal, se comparte con Chat, Imagine y Voice, y ningún
  comando permite consultarla: un lote puede consumir el uso conversacional
  sin avisar.
- Variables: `GROK_BIN`, `GROK_HOME` (directorio del CLI, por defecto `~/.grok`),
  `GROK_TIMEOUT` (por defecto 900), `GROK_TRANSLATE_SANDBOX`.

### Con la suscripción a Google: `--use_antigravity`

El mismo principio con `agy`, el CLI oficial de Antigravity: para quien paga Google
AI Pro o Ultra, la traducción se descuenta de la cuota de la suscripción en lugar
de facturarse por token. Es la única vía para utilizar esa cuota: Gemini CLI ya no
atiende estas cuentas desde el 18 de junio de 2026
([anuncio](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/)),
y el SDK de Antigravity solo acepta una clave API o un proyecto de Google Cloud.

```bash
# agy 1.2.11 ou plus récent : https://antigravity.google/docs/cli/install/
agy                                  # une fois : se connecter avec le compte de l'abonnement
aipmt --use_antigravity --file README.md --target_dir . --target_lang en
agy -p /usage --output-format json   # quota restant, sans en consommer
```

- **No queda abierta ninguna vía de pago.** agy solo recibe de su
  entorno una lista cerrada de variables — `PATH`, idioma y zona horaria,
  terminal, identidad, proxies y certificados, bus de sesión — y ninguna clave:
  varias de sus variables desvían una llamada sin mostrar nada (comprobado:
  una envía el documento a una pasarela de terceros, otra a un proyecto
  de Google Cloud con facturación), y una lista de exclusión dejaba alguna fuera en cada revisión.
  Antes de cualquier segmento, `agy -p /config`, que no consume cuota, debe mostrar
  los créditos de IA de pago desactivados, sin clave API ni proyecto de Google Cloud — la
  ausencia de un ajuste implica el rechazo —; de lo contrario, no se traduce nada; el registro de cada
  llamada debe acreditar después la suscripción (`authMethod=consumer`); de lo contrario,
  se rechaza la respuesta.
- **Aislamiento.** Cada llamada se ejecuta en un directorio personal privado y
  desechable, con un agente de traducción sin herramientas: sus ajustes, reglas,
  plugins, servidores MCP y hooks de agy no entran en él, no se añade nada a su
  historial y la sesión permanece en el llavero, que aipmt nunca lee.
  Si no se encuentra un agente, agy recurre silenciosamente a su agente de programación
  y sus herramientas: una línea completa del registro debe confirmar el agente correcto — un
  documento que cite ese mensaje no la sustituye —; de lo contrario, se rechaza.
- **Plataformas**: Linux, en una sesión que disponga de un llavero (bus de sesión
  D-Bus, Secret Service); se acepta macOS, sin haber realizado mediciones en él. Se rechaza
  en Windows, donde agy no lee las variables que aíslan cada llamada, y
  en Linux sin bus de sesión — sesión SSH, contenedor, servidor: allí agy
  guarda su token en un archivo de `~/.gemini`, que el aislamiento oculta. El
  rechazo se produce antes de cualquier ejecución, con su causa, en lugar de esperar un minuto
  a un código de inicio de sesión.
- **Modelos**: los de `agy models`. Los Gemini llevan el esfuerzo en su nombre
  (`gemini-helium-medium`…): un nombre sin sufijo se rechaza antes de la llamada,
  y `--reasoning_effort` no tiene efecto. Por defecto `gemini-helium-medium`,
  y `gemini-helium-low` en `--eco`, desde que agy dejó de ofrecer Gemini 3.8
  Flash. Medido el 19 de diciembre en este README, en japonés e hindi: siete
  traducciones de siete sin diferencias con el valor por defecto, seis de siete en `--eco`, con
  una palabra en negrita de diferencia. Gemini 4 Hydrogen (`gemini-4-hydrogen-medium`…)
  comparte esta cuota y consume más: 1,33 puntos de la ventana de
  5 horas con esfuerzo medio, frente a 0,68. Gemini 4 Neon y Carbon, más caros,
  utilizan `--model`, sin mediciones aquí. Claude tiene su propia cuota, mucho más
  pequeña: aproximadamente un 1 % de la ventana de 5 horas por llamada medida.
- **Cuota**: por grupo, una ventana de 5 horas y una semanal, en
  proporción al coste en tokens. Medido en la cuenta del autor, para este README
  de 62.000 caracteres: 0,68 puntos de la ventana de 5 horas en
  `gemini-helium-medium`, 0,50 en `gemini-helium-low`. El límite semanal,
  por su parte, depende del nivel. Los reintentos siguen lo que agy declara reintentable; en
  su defecto, nunca se vuelve a intentar con una ventana agotada: hace fallar cada
  archivo hasta el restablecimiento que muestra `/usage`.
- **Más lento que la API**: en el artículo denso de las mediciones, una mediana de 3 min 59 s por
  idioma en `gemini-3.8-flash-medium`, el valor por defecto hasta la 1.19.1,
  y 3 min 14 s en `gemini-3.7-flash-medium`, frente a 1 min 18 s con Gemini 3.7
  Flash mediante la API.
- **Interrupción**: Ctrl-C, o el cierre del terminal, detienen agy junto con
  el comando en lugar de dejar que termine su turno consumiendo su cuota; lo mismo ocurre
  con Codex, Grok CLI y OpenCode. Con `nohup`, la traducción continúa.
- Se rechaza en CI (`CI` o `GITHUB_ACTIONS` definido): la sesión reside en un
  llavero personal. En un runner, `--use_gemini` con `GOOGLE_API_KEY`.
- Variables: `AGY_BIN` (en su defecto, `PATH` y después `~/.local/bin/agy`),
  `AGY_TIMEOUT` (segundos por segmento, incluido el arranque, por defecto 900).

**Condiciones de uso: su cuenta está en juego.** Las
[condiciones de Antigravity](https://antigravity.google/terms) (sección 6) y sus
[preguntas frecuentes](https://antigravity.google/docs/faq/) prohíben acceder al servicio
mediante software de terceros utilizando la sesión de Antigravity — se citan Claude Code,
OpenClaw y OpenCode —, bajo pena de suspensión de la cuenta. aipmt
no lee ni reutiliza el token: ejecuta el binario oficial en el
[modo headless](https://antigravity.google/docs/cli/headless/) que Google
documenta para scripts y CI. Un miembro de Google consideró «estándar»
ejecutar `agy -p` desde un script local para el trabajo propio
([foro oficial, 25 de septiembre de 2026, respuesta no contractual](https://discuss.ai.google.dev/t/is-using-the-official-agy-cli-through-a-local-mcp-server-with-third-party-ai-agents-permitted/184829));
ningún texto resuelve el caso de una herramienta distribuida como esta.

**Solo documentos públicos.** Según la sección 5 de las mismas condiciones, los
intercambios — prompts, respuestas, metadatos — pueden utilizarse para mejorar los
productos y el aprendizaje automático de Google y ser revisados por
personas, incluso con una suscripción de pago. La exclusión se realiza mediante el ajuste
`enableTelemetry`, cuyo efecto no está documentado y que aipmt no establece; sus ajustes
de agy no se trasladan al entorno aislado. No envíe nada confidencial por esta vía.
### Con la suscripción de Claude: `--use_claude_code`

El mismo principio con `claude`, el CLI oficial de Claude Code, en modo `-p`: para
quien paga Claude Pro o Max, la traducción se descuenta de la cuota de
la suscripción en lugar de facturarse por token. No debe confundirse con
`--use_claude`, la API de Anthropic, facturada por uso.

```bash
claude                                   # une fois : /login avec le compte de l'abonnement
aipmt --use_claude_code --file README.md --target_dir . --target_lang en
```

- **No queda abierta ninguna vía de pago, y cada llamada lo demuestra.** Claude
  Code solo recibe de su entorno una lista cerrada de variables: ni
  clave API, ni token, ni proveedor cloud, ni marcador de la sesión de Claude Code
  desde la que se lance aipmt. Antes del primer segmento, `claude auth status` debe
  mostrar la conexión de suscripción, sin clave de Console, y `/usage`, que no consume
  cuota, debe acreditarlo; cada llamada lo acredita a su vez en su
  evento de inicialización; de lo contrario, se rechaza la respuesta.
- **Desactive el «extra usage»** (claude.ai, Configuración → Uso) para
  mantener el coste en cero euros: si está activado, toma el relevo cuando se agota una ventana y
  factura sin mostrar ningún error. aipmt detiene la traducción en cuanto el informe
  de cuota de una llamada lo indica, pero esa llamada ya se ha contabilizado.
- **Cuota compartida con sus sesiones de Claude Code.** Cada llamada informa
  del uso de las ventanas de 5 horas y de la semana; por encima del 80 %
  (`AIPMT_CLAUDE_MAX_UTILIZATION`), no se inicia ningún segmento más, para
  no agotar lo que necesita para su trabajo.
- **Aislamiento.** Cada llamada se ejecuta sin herramientas, en un directorio privado y
  desechable, en modo sin personalización: no se cargan sus `CLAUDE.md`, ni sus plugins,
  hooks, servidores MCP o ajustes, y no se conserva nada de la
  sesión. Los archivos adjuntos están desactivados: un `@chemin` en su documento
  sigue siendo texto y no abre ningún archivo (comprobado).
- **Modelos**: `sonnet` por defecto, con el esfuerzo `low`, y también en `--eco`:
  `--eco` no cambia nada en esta vía. Medido con los mismos documentos, `haiku`
  es el doble de lento —razona sin que se pueda impedir— por
  un coste apenas inferior, y `opus` rechaza contenidos de biología (punto
  siguiente). Ambos siguen disponibles mediante `--model`; estos alias siguen el
  último modelo de su familia. `fable` y las variantes `[1m]` se rechazan,
  porque recurren a créditos de pago. `--reasoning_effort` ajusta el esfuerzo,
  del que una traducción no obtiene ningún beneficio: el razonamiento medido es nulo o casi nulo.
- **Opus rechaza ciertos contenidos de biología.** Sus salvaguardas son más
  estrictas que las de Sonnet, y el mensaje de error de Anthropic advierte de que
  «a veces pueden marcar trabajos relacionados con la investigación biológica». Comprobado: una noticia breve de
  seguimiento sobre 279 moléculas generadas provocó el rechazo del artículo en los catorce
  idiomas. No se escribe nada: aipmt rechaza la respuesta interrumpida, identifica las
  salvaguardas y recomienda `--model sonnet`.
- Se rechaza en CI (`CI` o `GITHUB_ACTIONS` definido) y en Windows (sin medir).
- Variables: `AIPMT_CLAUDE_BIN` (en su defecto, el `PATH`, y después `~/.local/bin/claude`),
  `AIPMT_CLAUDE_TIMEOUT` (segundos por segmento, por defecto 900),
  `AIPMT_CLAUDE_MAX_UTILIZATION` (por defecto 0,8), `CLAUDE_CONFIG_DIR` (la cuenta de
  Claude Code, nunca tomada de un `.env` del proyecto); directorios de trabajo bajo
  `XDG_CACHE_HOME/aipmt/claude-code` (por defecto `~/.cache`).

**Condiciones de uso: es su cuenta la que queda comprometida.** La
[página legal de Claude Code](https://code.claude.com/docs/en/legal-and-compliance)
no impide que «un usuario final inicie sesión en el binario de Claude Code sin modificar
con su propia suscripción de Claude»: eso es lo que hace aipmt, que ejecuta el
binario oficial y nunca lee el token. Pero Anthropic «no permite
que desarrolladores externos […] canalicen solicitudes mediante credenciales de los planes Free, Pro o Max
en nombre de sus usuarios», prefiere la clave API para las herramientas
de terceros, «incluidos los proyectos de código abierto», y se reserva el derecho de descontar su
uso de los créditos de pago
([ayuda de Claude](https://support.claude.com/en/articles/13189465-logging-in-to-your-claude-account)).
Ningún texto resuelve el caso de una herramienta distribuida que ejecuta el binario.

**Datos**: en las cuentas Free, Pro y Max, el entrenamiento de los modelos
también se aplica a Claude Code cuando el ajuste de privacidad lo permite
([página sobre datos](https://code.claude.com/docs/en/data-usage)). aipmt no conserva
ninguna transcripción local (`--no-session-persistence`). No envíe a través de él
nada confidencial.

### Hacia el proveedor que elija: `--use_opencode`

[OpenCode](https://opencode.ai) es un agente de código open source (MIT) que
enruta hacia los proveedores configurados en él: clave API, suscripción,
pasarela OpenCode Zen (modelos gratuitos, sin cuenta) o modelo local. Aquí se
han medido dos vías de principio a fin, Zen y Ollama.

```bash
curl -fsSL https://opencode.ai/install | bash   # ou : npm install -g opencode-ai
opencode models                                 # les modèles, au format provider/modèle
opencode auth login                             # facultatif : brancher un fournisseur

# gratuit, sans compte ni clé — données utilisables pour l'entraînement
aipmt --use_opencode --model opencode/mimo-v2.5-free --file README.md --target_dir . --target_lang en
# local, hors ligne
aipmt --use_opencode --model ollama/qwen2.5:7b --file README.md --target_dir . --target_lang de
# sur un abonnement déjà payé
aipmt --use_opencode --model github-copilot/gpt-5 --file README.md --target_dir . --target_lang ja
```

`--model` es obligatorio: sin él, OpenCode recurriría a un modelo gratuito
cuyos intercambios pueden utilizarse para el entrenamiento, y esa elección no se hace
por usted.

Aislamiento en cada llamada:

- una configuración inline, con prioridad sobre la suya, define un agente `aipmt`
  con todas las herramientas denegadas (`permission: { "*": "deny" }`), uso compartido de
  sesión desactivado, `--pure`, nunca `--auto`;
- directorio de trabajo desechable y vacío, `OPENCODE_DISABLE_PROJECT_CONFIG` y
  `OPENCODE_DISABLE_CLAUDE_CODE` establecidos; sin ellos, OpenCode inyecta en el
  prompt el `AGENTS.md` del directorio actual y `~/.claude/CLAUDE.md`. El
  `~/.config/opencode/AGENTS.md` global sigue inyectándose, OpenCode no permite
  excluirlo;
- contrato de salida: código de retorno 0, ningún evento `error`, ninguna llamada
  a herramientas, último paso en `stop`, texto no vacío y el agente `aipmt`
  efectivamente cargado; un `--agent` desconocido no hace fallar OpenCode,
  que recurre silenciosamente al agente de programación;
- no se transmite ninguna clave de `aipmt`, salvo `OPENCODE_API_KEY`, la clave
  del propio OpenCode. Los proveedores se configuran en OpenCode, no en
  el `.env` de `aipmt`.

Conviene saber:

- Los modelos gratuitos de Zen cambian, tienen límites no documentados y
  sus intercambios pueden utilizarse para el entrenamiento: para documentación
  pública, no para contenido privado.
- Un modelo local debe ofrecer al menos 16 k tokens de contexto, ya que los segmentos
  llegan hasta 16.000 caracteres. Ollama suele configurar 4.096: utilice
  un `Modelfile` con `PARAMETER num_ctx 32768`.
- `--eco` no tiene efecto; `--reasoning_effort` se transmite tal cual como
  `--variant` de OpenCode.
- OpenCode registra cada sesión en `~/.local/share/opencode/`.
- Variables: `OPENCODE_BIN` (en su defecto, el `PATH`, y después `~/.opencode/bin/opencode`),
  `OPENCODE_TIMEOUT` (segundos por segmento, por defecto 600). `OPENCODE_CONFIG`
  se pasa tal cual a OpenCode.

Ejemplo de un modelo local mediante Ollama, en `~/.config/opencode/opencode.json`:

```bash
ollama pull gpt-oss:20b
printf 'FROM gpt-oss:20b\nPARAMETER num_ctx 32768\n' > gpt-oss-20b-32k.Modelfile
ollama create gpt-oss-20b-32k -f gpt-oss-20b-32k.Modelfile
```

```json
{
  "$schema": "https://opencode.ai/config.json",
  "provider": {
    "ollama": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "Ollama (local)",
      "options": { "baseURL": "http://127.0.0.1:11434/v1" },
      "models": {
        "gpt-oss-20b-32k": {
          "name": "gpt-oss 20B (32k, sans réflexion)",
          "limit": { "context": 32768, "output": 8192 },
          "options": { "reasoningEffort": "none" }
        }
      }
    }
  }
}
```

`reasoningEffort: "none"` desactiva la reflexión que Ollama activa por defecto en estos
modelos y que un Modelfile no puede desactivar. Medido con una frase de
seis palabras: 919 tokens de reflexión y 68 segundos sin la opción, 9 tokens con ella.

### Hacia más de 400 modelos: `--use_openrouter`

OpenRouter es un enrutador facturado por uso, con un saldo único, que da acceso a
modelos alojados por terceros, incluidos los modelos chinos abiertos que ningún
otro provider ofrece aquí.

```bash
aipmt --use_openrouter --model z-ai/glm-5.2 --file README.md --target_dir . --target_lang en
```

`--model` es obligatorio. Un preflight, ejecutado antes de cualquier facturación, resuelve
dos particularidades del enrutamiento:

- **Un mismo modelo lo ofrecen decenas de proveedores de alojamiento con límites
  distintos**: en `z-ai/glm-5.3-flash`, 23 proveedores de alojamiento, uno de ellos limitado a
  2.048 tokens de salida. El preflight lee `/api/v1/models/{modèle}/endpoints`,
  descarta los proveedores de alojamiento con menos de 8.000 tokens de salida o con estado degradado, y
  fija los demás mediante `allow_fallbacks: false`.
- **El razonamiento se factura a la tarifa de salida**: 107 tokens frente a 2 para
  una respuesta «OK» de `z-ai/glm-5.2`. Está desactivado por defecto; los modelos
  que lo imponen reciben el esfuerzo más bajo que aceptan, ya que el valor por defecto del
  catálogo puede saturar la salida antes de que termine la traducción.
  `--reasoning_effort` sigue teniendo prioridad.

```
→ OpenRouter : 30 hébergeur(s) épinglé(s) sur 33, contexte 1048576 tokens,
  sortie plafonnée à 32768, raisonnement coupé
```

- La ventana de contexto procede del catálogo. Un modelo con menos de 16.400 tokens se
  rechaza antes de cualquier llamada: 8.400 para el prompt y el segmento, 8.000 de salida
  como mínimo.
- Un slug ausente del catálogo, un catálogo inaccesible o la ausencia
  de un proveedor de alojamiento que cumpla el límite detienen el comando.
- `finish_reason=length` con una salida vacía indica un presupuesto consumido por el
  razonamiento, no un truncamiento: el mensaje distingue ambos casos.
- `--eco` no tiene efecto.
- Variables: `OPENROUTER_API_KEY` (<https://openrouter.ai/keys>),
  `OPENROUTER_BASE_URL` (por defecto `https://openrouter.ai/api/v1`, `https://`
  obligatorio), `OPENROUTER_TIMEOUT` (por defecto 900), `OPENROUTER_PREFLIGHT_TIMEOUT`
  (por defecto 30).

### Nota de traducción

`--add_translation_note` añade una nota, en `bottom` (por defecto), `top` (después del
front matter) o `both` (`--note_position`), con el formato `legacy` (párrafo en
negrita, por defecto) o `marker` (`--note_format`). El formato `marker` es una
definición de referencia Markdown invisible,
`[ai-translation-note-<placement>]: <> "v=1 source=… target=… model=… date=…"`,
seguida de una cita en negrita: legible en GitHub y utilizable durante el build por un
plugin remark.

```bash
aipmt --file article.mdx --target_lang en --add_translation_note --note_format marker --note_position top
```

## Mediciones detalladas

Todas las mediciones son traducciones realmente ejecutadas con `aipmt`, a
catorce idiomas: en, es, de, it, pt, nl, pl, sv, ro, ja, ko, zh, ar, hi.
**Escritas** cuenta los archivos que los controles han dejado pasar; **Sin
diferencias**, aquellos en los que `scripts/compare_structure.py` no detecta nada: mismo número de
secciones, subtítulos, enlaces, URL distintas, bloques de código,
códigos inline, filas de tabla, bloques de cita y palabras en negrita.

«Sin diferencias» significa «nada detectado», no «idéntico»: el comparador
cuenta elementos sin leer su contenido. No señala ni un título de
nivel 4 eliminado, ni el texto de un código inline sustituido, ni una bandera
cambiada, ni un enlace interno generado con un paréntesis de más,
`[texte]((#ancre))`, que ya no lleva a ninguna parte, y tampoco evalúa el
idioma.

### Artículo de seguimiento denso, modo `--news`

Una edición del [seguimiento de IA de jls42.org](https://jls42.org/fr/news):
589 líneas, 140 enlaces, 21 secciones, 3 citas en inglés protegidas. Campaña
del 4 y 5 de septiembre de 2026.

| Modelo                                          | Acceso              | Escritas | Sin diferencias   | Mediana/idioma |
| ----------------------------------------------- | ------------------ | ------- | ------------ | -------------- |
| `gemini-3.7-flash`                              | API Google         | 14/14   | ✅ **14/14** | 1 min 18 s     |
| `gemini-3.8-flash-medium` (`--use_antigravity`) | suscripción Google  | 14/14   | ✅ **14/14** | 3 min 59 s     |
| `gemini-3.7-flash-medium` (`--use_antigravity`) | suscripción Google  | 14/14   | ✅ **14/14** | 3 min 14 s     |
| `claude-sonnet-5-5`                             | API Anthropic      | 14/14   | ✅ **14/14** | 3 min 37 s     |
| `gpt-5.6-sol` (`--use_codex`)                   | suscripción ChatGPT | 14/14   | ✅ **14/14** | 11 min 28 s    |
| `z-ai/glm-5.2`                                  | OpenRouter         | 14/14   | ✅ **14/14** | 5 min 37 s     |
| `qwen/qwen3.8-flash`                            | OpenRouter         | 14/14   | ✅ **14/14** | 26 min 23 s    |
| `sonnet` (`--use_claude_code`)                  | suscripción Claude  | 14/14   | ⚠️ 13/14     | 6 min 49 s     |
| `claude-sonnet-5`                               | API Anthropic      | 14/14   | ⚠️ 11/14     | 6 min 31 s     |
| `haiku` (`--use_claude_code`)                   | suscripción Claude  | 14/14   | ⚠️ 11/14     | 15 min 54 s    |
| `claude-haiku-5-5`                              | API Anthropic      | 14/14   | ⚠️ 11/14     | 2 min 54 s     |
| `claude-haiku-4-5`                              | API Anthropic      | 14/14   | ⚠️ 7/14      | 6 min 00 s     |
| `opencode/mimo-v2.5-free`                       | OpenCode Zen       | 13/14   | ❌ 11/14     | 9 min 27 s     |
| `qwen/qwen3.7-flash`                            | OpenRouter         | 13/14   | ❌ 8/14      | 10 min 09 s    |
| `ollama/gpt-oss-20b-32k`                        | local              | 10/14   | ❌ 7/14      | 12 min 39 s    |
| `mistral-large-latest`                          | API Mistral        | 11/14   | ❌ 5/14      | 5 min 32 s     |
| `deepseek/deepseek-v4-flash-0731`               | OpenRouter         | 4/14    | ❌ 3/14      | 37 min 27 s    |
| `grok-4.6` (`--use_grok_cli`)                   | suscripción Grok    | 1/14    | ❌ 1/14      | 23 min 11 s    |
| `opus` (`--use_claude_code`)                    | suscripción Claude  | 0/14    | ❌ 0/14      | —              |

Grok volvió a medirse el 9 de septiembre con otra edición del mismo seguimiento
(356 líneas): 9 idiomas escritos de 14, 8 sin diferencias. Esa es la cifra que
figura en la tabla inicial. No se incluyen tres campañas interrumpidas:
`qwen3.5-27b` (9 idiomas) y `kimi-k2.6` (4) por falta de saldo,
`z-ai/glm-5.3-flash` cuyos dos fallos se debían a un ajuste de razonamiento
que el provider corrige desde entonces. Las filas de OpenRouter se midieron con
los ajustes por defecto del enrutador, antes de `--use_openrouter`; `z-ai/glm-5.2`,
medido de nuevo con el provider incluido, obtiene el mismo 14/14. Las cifras se
recalcularon el 10 de septiembre con el comparador actual: `qwen3.8-flash` y
`qwen3.7-flash` ganan un idioma cada uno respecto a la primera
publicación; las demás no cambian.

Las filas `--use_antigravity` se midieron el 26 de septiembre con el mismo
artículo, con cuatro traducciones en paralelo: `gemini-3.7-flash-medium` por la mañana,
`gemini-3.8-flash-medium` por la tarde. En inglés, cada uno eliminó por sí mismo
las tres líneas de traducción al francés bajo las citas, sin inventar ninguna
bandera, y las citas en inglés están intactas: la limpieza de respaldo no
tuvo que hacer nada. En `--eco` (`gemini-3.7-flash-low`), con solo cuatro idiomas
(en, ja, ar, hi): 4 escritos de 4, todos sin diferencias, con una mediana de
1 min 52 s. Comprobación adicional el mismo día con una edición más reciente del seguimiento,
la del 25 de septiembre (438 líneas, 2 citas en inglés), traducida fuera del
blog por `gemini-3.7-flash-medium`: 14 escritos de 14, todos sin diferencias, de 87 a
128 s por idioma.

Las filas `--use_claude_code` se midieron el 26 de septiembre con el mismo
artículo, con cuatro traducciones en paralelo, con el esfuerzo `low`. Con `sonnet`, las
citas en inglés están intactas en los catorce idiomas y, en inglés, el
modelo eliminó por sí mismo las líneas de traducción al francés, sin inventar ninguna
bandera. `opus` no escribió ningún idioma: en cada uno, sus salvaguardas
detuvieron la respuesta en el último segmento, a causa de una noticia breve sobre 279 moléculas
generadas para un sitio de unión. Enviada sola, esta noticia se rechaza
por la categoría «bio»; `sonnet` la tradujo en todos los idiomas. `haiku` escribe
los catorce idiomas; en tres (en, pl, ro), un título de sección pasa del
nivel 2 al nivel 1. Razona sin que se pueda impedir —el 61 % de
sus tokens de salida—, de ahí que tarde más del doble que `sonnet`.

Las filas `claude-sonnet-5-5`, `claude-haiku-5-5` y `claude-haiku-4-5` se
midieron el 18 de octubre mediante la API de Anthropic, con el mismo artículo, con cuatro
traducciones en paralelo por modelo. Sonnet 5.5 rechaza que se desactive su
reflexión: aipmt le envía el ajuste más bajo que acepta, y sus
respuestas no contienen ninguna. Escribe los catorce idiomas sin diferencias y sin
repetir ningún segmento; en inglés, eliminó por sí mismo las líneas de
traducción al francés, sin inventar ninguna bandera, y las citas en inglés están
intactas en todos los idiomas. Haiku 5.5 se mide con su reflexión adaptativa: con la reflexión
desactivada, dejaba párrafos enteros en francés, que el control rechaza:
3 idiomas escritos de 14. Los dos Haiku tropiezan con la misma noticia breve: Haiku 5.5
cambia el nivel de su título o lo duplica en japonés, coreano y
chino; Haiku 4.5 lo pasa al nivel 1 en siete idiomas y lo deja en
francés en japonés. Haiku 4.5 cuesta 3,67 $ por los dos documentos en los
catorce idiomas, Haiku 5.5 0,57 $, Sonnet 5.5 9,21 $.
### README de este proyecto, Markdown estándar

Revisión fijada el 9 de septiembre de 2026: 785 líneas, 285 códigos en línea, 40
cierres de bloques, 89 líneas de tabla. Cuatro traducciones en paralelo.

| Modelo                                          | Escritas | Sin diferencias | Mediana/idioma | Qué difiere                                                           |
| ----------------------------------------------- | ------- | ---------- | -------------- | ------------------------------------------------------------------------ |
| `gemini-3.8-flash-medium` (`--use_antigravity`) | 14/14   | ✅ 14/14   | 1 min 43 s     | nada                                                                     |
| `opus` (`--use_claude_code`)                    | 14/14   | ✅ 14/14   | 1 min 48 s     | nada                                                                     |
| `haiku` (`--use_claude_code`)                   | 14/14   | ✅ 14/14   | 4 min 02 s     | nada para el comparador; enlaces internos duplicados (en)                   |
| `claude-sonnet-5-5`                             | 14/14   | ✅ 14/14   | 1 min 18 s     | nada                                                                     |
| `claude-haiku-4-5`                              | 14/14   | ✅ 14/14   | 2 min 06 s     | nada                                                                     |
| `gemini-3.7-flash`                              | 14/14   | ⚠️ 13/14   | 36 s           | una palabra en negrita (ja)                                                      |
| `gemini-3.7-flash-medium` (`--use_antigravity`) | 14/14   | ⚠️ 13/14   | 1 min 22 s     | una palabra en negrita (ko)                                                      |
| `sonnet` (`--use_claude_code`)                  | 14/14   | ⚠️ 13/14   | 2 min 20 s     | una línea de tabla pegada a la anterior (ar)                         |
| `claude-sonnet-5`                               | 14/14   | ⚠️ 12/14   | 2 min 56 s     | un enlace (sv), una palabra en negrita (zh)                                        |
| `gpt-5.6-sol` (`--use_codex`)                   | 14/14   | ⚠️ 12/14   | 6 min 46 s     | una palabra en negrita (ar, ja)                                                  |
| `z-ai/glm-5.2` (OpenRouter)                     | 14/14   | ⚠️ 11/14   | 2 min 34 s     | una palabra en negrita (hi, ja, ko)                                              |
| `qwen/qwen3.7-flash`                            | 14/14   | ⚠️ 10/14   | 2 min 17 s     | 40 códigos en línea añadidos en árabe; negrita (hi, ja, ko)                   |
| `claude-haiku-5-5`                              | 12/14   | ❌ 12/14   | 1 min 14 s     | 2 idiomas rechazados (ar, hi): códigos en línea perdidos en la respuesta        |
| `mistral-large-latest`                          | 14/14   | ❌ 1/14    | 2 min 44 s     | una sección perdida (ar, hi, ko); bloques de código añadidos (ja, ko, ro, zh) |

Dos campañas interrumpidas no están puntuadas: Grok, sesión CLI caducada
tras doce idiomas (once sin diferencias), y `qwen3.8-flash`, HTTP 429 de su
proveedor de alojamiento tras dos. `opencode/mimo-v2.5-free` y `ollama/gpt-oss-20b-32k`
no se volvieron a medir en esta revisión; en la de los días 4 y 5 de septiembre,
con 277 líneas menos, cada uno generaba 9 traducciones de 14, de las cuales 7
y 1 sin diferencias.

Las filas `--use_antigravity` y `--use_claude_code` no se midieron en
la revisión fijada, sino el 26 de septiembre en la publicada con la 1.14.0 — y
las filas `claude-sonnet-5-5`, `claude-haiku-5-5` y `claude-haiku-4-5` el 18 de
octubre, en la misma: 600 líneas, 257 códigos en línea, 30 cierres de bloques, 85
líneas de tabla. Al tener
185 líneas menos, no se puede comparar punto por punto con las demás filas;
esas filas sí se pueden comparar entre sí. En cuanto a los enlaces internos, que el
comparador no comprueba, `gemini-3.8-flash-medium` los mantuvo intactos en
los catorce idiomas, `gemini-3.7-flash-medium` los rompió en italiano;
`sonnet` y `opus` los mantuvieron intactos en todos, `haiku` los duplicó en
inglés; `claude-sonnet-5-5` y `claude-haiku-4-5` los mantuvieron intactos en
los catorce idiomas, `claude-haiku-5-5` en los doce en los que escribió.

### Cuatro README de proyectos conocidos

FastAPI, Ollama, tldr-pages y Vue.js, tomados tal cual de GitHub — unos
documentos más fáciles que los dos anteriores. La campaña se centraba en los modelos
con dificultades; Gemini sirve como punto de comparación.

| Modelo                    | Alcance                  | Escritas | Sin diferencias   |
| ------------------------- | -------------------------- | ------- | ------------ |
| `gemini-3.7-flash`        | 4 proyectos × 14 idiomas     | 56/56   | ✅ **55/56** |
| `opencode/mimo-v2.5-free` | 4 proyectos × 14 idiomas     | 55/56   | ❌ 47/56     |
| `grok-4.6` (suscripción)   | 4 proyectos × ar, hi, ja, zh | 16/16   | ❌ 14/16     |
| `ollama/gpt-oss-20b-32k`  | 4 proyectos × ar, hi, ja, zh | 15/16   | ❌ 9/16      |

### Qué no son estas mediciones

- **No son una clasificación exhaustiva**: solo OpenRouter ofrece más de cuatrocientos
  modelos, y se han medido unos quince.
- **Son duraciones orientativas**: de tres a seis traducciones en paralelo según
  las campañas, y la velocidad de un proveedor varía a lo largo del día.
- **Son observaciones fechadas**: los modelos cambian bajo el mismo nombre, y sus
  documentos no son los nuestros.

Para repetir la medición con sus documentos, sobre una copia fijada del archivo:

```bash
aipmt --file reference.md --target_dir out/ --source_lang fr --target_lang ja --use_gemini --force
aipmt --file veille.mdx   --target_dir out/ --source_lang fr --target_lang ja --use_gemini --news --force
python scripts/compare_structure.py reference.md out/reference-ja.md
# « structure identique », ou la liste des écarts — sortie 0 si identique, 1 sinon
```

## Contribuir

```bash
git clone https://github.com/jls42/ai-powered-markdown-translator.git
cd ai-powered-markdown-translator
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt   # les dépendances, lock entièrement épinglé
pip install -e .                  # le paquet lui-même, en mode éditable
```

Las dos líneas son necesarias: sin `pip install -e .`, `python -m aipmt`
responde `No module named aipmt`.

Herramientas de calidad, opcionales pero recomendadas:

```bash
pipx install pre-commit               # hors venv — absent des requirements
pip install -r requirements-dev.txt   # detect-secrets, pip-audit, mypy, lizard
pre-commit install                    # hooks rapides à chaque commit
pre-commit install --hook-type pre-push  # mypy, SAST, pip-audit, tests avant chaque push
```

Las 28 traducciones del repositorio (README y CHANGELOG, catorce idiomas) se
regeneran con `./regen_translations.sh --force` — Codex y `gpt-6.1-sol` con
la suscripción a ChatGPT por defecto, cuatro en paralelo. `REGEN_PROVIDER` y
`REGEN_MODEL` cambian la vía: `antigravity` sigue usando una suscripción, la
de Google, y se permite sin excepción; una API de pago (`openai`, `gemini`,
`grok`, `openrouter`) se rechaza sin `REGEN_ALLOW_PAID_API=1`;
`REGEN_JOB_TIMEOUT` limita cada job (600 s, 1.800 s en Codex y
Antigravity). Los detalles de las herramientas están en `CLAUDE.md`.

## Proyectos que utilizan este script

- **[jls42.org](https://jls42.org)** — blog personal publicado en 15 idiomas. Su
  [seguimiento diario de la IA](https://jls42.org/fr/news) se traduce cada día
  con esta herramienta y sirve como documento de referencia para las mediciones anteriores.

## Autor

Julien LE SAUX
Correo electrónico: contact@jls42.org

## Licencia

GNU GENERAL PUBLIC LICENSE Versión 3. Véase [LICENSE](https://github.com/jls42/ai-powered-markdown-translator/blob/main/LICENSE).

## Advertencia

Este programa se distribuye **sin ninguna garantía**, conforme a las
secciones 15 y 16 de la GPL v3: se proporciona «tal cual», sin garantía de comerciabilidad
ni de idoneidad para un fin determinado, y su autor no puede ser
considerado responsable de ningún daño derivado de su uso. El texto de la
licencia prevalece sobre este resumen.

- **Revise antes de publicar.** Las protecciones cubren los bloques de código, el
  código en línea, las URL, las anclas y las citas del modo `--news` — no los
  títulos, las tablas, el front matter ni el sentido de sus frases.
- **Sus documentos se envían al proveedor elegido**, bajo sus condiciones
  de uso y su política de datos. Algunos modelos gratuitos pueden
  reutilizar sus intercambios para el entrenamiento, y las condiciones de Antigravity
  permiten a Google reutilizarlos y hacer que los revisen personas,
  incluso con una suscripción de pago; un modelo local es la única vía que evita
  que cualquier dato salga de su equipo.
- **Las llamadas a la API se le facturan.** Este programa no limita el
  gasto: un documento largo, un reintento tras un fallo o un modelo que razona
  mucho cuestan más.
- **Las mediciones publicadas son observaciones fechadas**, no garantías.

Los nombres de productos y empresas citados pertenecen a sus respectivos
titulares. Este proyecto no está afiliado a ninguno de ellos.

**Artículo traducido del francés al español con gpt-6.1-sol.**
