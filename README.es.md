# Pasta vira agente — tu carpeta organizada con un mapa breve se convierte en el agente

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Tu carpeta es el agente](guia/assets/banner-es.jpg)](https://inematds.github.io/pasta-vira-agente/guia/es/)

## Qué es

Un kit gratuito que convierte una carpeta común en tu "agente". Organizas los archivos en subcarpetas, pones un
mapa breve (`AGENTS.md`) en la raíz y un `contexto.md` en cada subcarpeta. Luego abres la carpeta en Claude Code, Codex o Gemini, y
la IA lee el mapa, consulta solo lo que pide la pregunta y responde con tus archivos. Sirve para quienes quieren una IA que conozca
su trabajo sin armar un enjambre de agentes ni pagar suscripciones a diez herramientas. Necesitas una de estas IAs y Python 3 para el
verificador.

- 📖 Guía (qué es y en qué orden armarlo): **https://inematds.github.io/pasta-vira-agente/guia/es/**
- 🛠️ Construir desde cero, paso a paso: **[PLAYBOOK.md](PLAYBOOK.md)**
- Python 3 solo con la biblioteca estándar. Sin servidor, sin API, sin instalar paquetes.

## Empieza con tu IA

Pega esto en tu IA (Claude Code o Codex). Primero te explica y espera tu aprobación antes de hacer cualquier cambio:

```text
Leia o repositório https://github.com/inematds/pasta-vira-agente (o README, a pasta modelo/ e o mapa.py). Me explique em linguagem simples a ideia: uma pasta organizada com um mapa curto no AGENTS.md e um contexto.md em cada subpasta, para qualquer IA achar sozinha o que precisa. Depois me pergunte em que eu trabalho e onde ficam hoje os meus arquivos (documentos, modelos de texto, clientes, alunos, casos). Não mude nada antes do meu sim. Com o meu sim: copie a pasta modelo/ para um lugar que eu escolher, me ajude a separar os meus arquivos nas subpastas certas, escreva o contexto.md de cada uma com as minhas regras, rode o mapa.py para conferir e me mostre o resultado. No fim, me faça uma pergunta de teste sobre a pasta e responda lendo só o que o mapa indica.
```

---

## Qué incluye el kit

| Pieza | Qué hace |
|---|---|
| `modelo/` | La carpeta que funciona como agente, lista para copiar. Incluye `AGENTS.md` (mapa), `CLAUDE.md` y `GEMINI.md` de 1 línea que apuntan al mapa, `regras.md` y tres subcarpetas con `contexto.md` |
| `exemplos/marca/` | Ejemplo ficticio de un kit de marca de la tostadora de café "Café Serra Azul" (identidad, tono de escritura, logotipo SVG, un archivo por cliente) |
| `exemplos/turma/` | Ejemplo ficticio de un grupo de Excel básico (alumnos en CSV, una página por clase, reglas) |
| `mapa.py` | Actualiza el árbol en `AGENTS.md` y verifica si el mapa supera el límite (60 líneas), si alguna subcarpeta carece de `contexto.md`, si hay enlaces rotos o si `CLAUDE.md`/`GEMINI.md` no apuntan al mapa |
| `mesma-pergunta.sh` | Hace la misma pregunta, en la misma carpeta, a Claude Code, Codex y Gemini (Antigravity), mediante la suscripción, y guarda las respuestas una al lado de la otra en `provas/` |
| `provas/` | Las respuestas reales de las IAs en los dos ejemplos |
| `tests/` | 8 pruebas de `mapa.py` (`python3 -m unittest`) |

## La idea en 4 reglas

1. **Usa `AGENTS.md` como mapa.** Indica qué hay en cada subcarpeta y dónde leer para cada tipo de pregunta. Mantenlo breve (límite de 60 líneas) y deja las instrucciones detalladas fuera del mapa.
2. **Cada subcarpeta tiene su propio `contexto.md`.** Allí se indica qué contiene la subcarpeta, cuándo leerla y qué reglas se aplican.
3. **Deja que el modelo navegue por los prompts sin enviárselos.** La IA solo abre lo que pide la pregunta.
4. **Guarda la memoria en la carpeta.** Si cambias de IA, abre la misma carpeta para seguir recibiendo respuestas.

`CLAUDE.md` (Claude Code) y `GEMINI.md` (Gemini) tienen una sola línea que dice "lee `AGENTS.md`". Codex ya lee `AGENTS.md`
directamente. Así hay un solo mapa para todas.

## Compartir con el equipo

La carpeta funciona como cualquier otra. Ponla en una carpeta sincronizada (Google Drive, OneDrive, Dropbox) y da acceso a quien lo necesite.
Cada persona abre la copia local en su IA. Quien solo consulta recibe permiso de lectura y quien mantiene el mapa recibe permiso de edición. Ejecuta
`python3 mapa.py conferir <pasta>` después de hacer cambios para mantener el mapa actualizado.

## El proceso, de principio a fin

| # | Paso | Comando | Quién lo hace |
|---|---|---|---|
| 1 | Copiar el modelo a tu carpeta | `cp -r modelo ~/minha-pasta-agente` | 🧠 tú (o la IA con tu aprobación) |
| 2 | Organizar tus archivos en las subcarpetas (`documentos/`, `modelos/`, `registros/`. Crea otras si las necesitas) | — | 🧠 tú + 🤖 IA |
| 3 | Escribir el `contexto.md` de cada subcarpeta (qué contiene, cuándo leerla, reglas) | — | 🧠 tú + 🤖 IA |
| 4 | Actualizar el árbol del mapa y verificar la carpeta | `python3 mapa.py atualizar ~/minha-pasta-agente` | ⚙️ script |
| 5 | Corregir lo que señale el verificador hasta que aparezca `APROVADO` | `python3 mapa.py conferir ~/minha-pasta-agente` | ⚙️ script + 🧠 tú |
| 6 | Abrir la carpeta en la IA y hacer una pregunta | `cd ~/minha-pasta-agente && claude` (o `codex`, `agy`) | 🤖 IA |
| 7 | (Opcional) Comprobar que distintas IAs responden igual | `bash mesma-pergunta.sh ~/minha-pasta-agente "sua pergunta"` | ⚙️ script + 🤖 IAs |
| 8 | Volver a verificar cada vez que hagas cambios en la carpeta | `python3 mapa.py atualizar ~/minha-pasta-agente` | ⚙️ script |

## Instalación técnica

**Requisitos previos:** Python 3.8+ (solo la biblioteca estándar), bash y al menos una IA de terminal, como Claude Code (`claude`),
Codex (`codex`) o Antigravity (`agy`, para Gemini). Probado en Linux con Python 3.12 el 11/12/2026.

```bash
git clone https://github.com/inematds/pasta-vira-agente
cd pasta-vira-agente
python3 -m unittest                      # 8 testes do conferidor
python3 mapa.py conferir exemplos/marca  # APROVADO
python3 mapa.py conferir exemplos/turma  # APROVADO
```

**`mapa.py`**
- `conferir <pasta> [--teto N]` imprime `APROVADO` (código de salida 0) o `REPROVADO` con la lista de problemas (código de salida 1).
- `atualizar <pasta>` reescribe el árbol entre `<!-- arvore:inicio -->` y `<!-- arvore:fim -->` en `AGENTS.md` y verifica la carpeta.

**`mesma-pergunta.sh <pasta> "<pergunta>" [nome]`**
- Ejecuta `claude -p` (solo herramientas de lectura), `codex exec -s read-only --skip-git-repo-check -` y `agy -p --mode plan`
  (modelo en `GEMINI_MODELO`, con `gemini-4-neon-medium` como valor predeterminado), cada uno con el límite `TEMPO` (300 s) y stdin cerrado.
- Omite una IA con `SEM_CLAUDE=1`, `SEM_CODEX=1` o `SEM_GEMINI=1`. Todo funciona con la suscripción de cada IA, sin usar ninguna API.
- Genera `provas/<nome>/{claude,codex,gemini}.md`, `resumo.txt` (código y tiempo) y `lado-a-lado.md`.

**Las pruebas (`tests/test_mapa.py`)** comprueban que una carpeta válida pasa la verificación. Cubren los casos en que falta `AGENTS.md`,
el mapa supera el límite, una subcarpeta carece de `contexto.md`, hay un enlace roto o `CLAUDE.md` no apunta al mapa. También comprueban que
`atualizar` escribe el árbol y que los tres ejemplos del kit pasan la verificación.

Consulta los límites de lo que se probó en [LIMITES.md](LIMITES.md).

## Relacionados en INEMA

- [cerebro-com-portaria](https://github.com/inematds/cerebro-com-portaria) es una carpeta que funciona como cerebro para varios agentes,
  con un control de entrada que verifica cada dato nuevo antes de incorporarlo. Úsala cuando la carpeta reciba datos externos.
- Este kit cubre el paso previo de organizar la carpeta y el mapa para que cualquier IA pueda navegar por ella.

Contenido abierto y gratuito de [INEMA.CLUB](https://inema.club).
