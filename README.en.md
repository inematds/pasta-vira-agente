# Pasta vira agente — your organized folder with a short map becomes the agent

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Your folder becomes the agent](guia/assets/banner-en.jpg)](https://inematds.github.io/pasta-vira-agente/guia/en/)

## What it is

A free kit that turns an ordinary folder into your "agent". You organize your files into subfolders, put a
short map (`AGENTS.md`) in the root, and add a `contexto.md` to each subfolder. Then you open the folder in Claude Code,
Codex, or Gemini, and the AI reads the map, goes only where the question leads, and answers using your files. It's for
anyone who wants an AI that knows their work without building a swarm of agents or subscribing to ten tools. You'll need
one of these AIs and Python 3 for the checker.

- 📖 Guide (what it is and what order to set it up in): **https://inematds.github.io/pasta-vira-agente/guia/en/**
- 🛠️ Build from scratch, step by step: **[PLAYBOOK.md](PLAYBOOK.md)**
- Python 3 with the standard library only. No server, no API, no packages to install.

## Start with your AI

Paste this into your AI (Claude Code or Codex). It explains first and waits for your approval before changing anything:

```text
Read the repository at https://github.com/inematds/pasta-vira-agente (the README, the modelo/ folder, and mapa.py). Explain the idea to me in plain language: an organized folder with a short map in AGENTS.md and a contexto.md in each subfolder so any AI can find what it needs on its own. Then ask me what kind of work I do and where I currently keep my files (documents, text templates, clients, students, cases). Don't change anything until I say yes. Once I say yes: copy the modelo/ folder to a location I choose, help me sort my files into the right subfolders, write each subfolder's contexto.md with my rules, run mapa.py to check the folder, and show me the result. Finally, ask me a test question about the folder and answer it by reading only what the map points to.
```

---

## What's included in the kit

| Item | What it does |
|---|---|
| `modelo/` | The agent folder, ready to copy: `AGENTS.md` (the map), 1-line `CLAUDE.md` and `GEMINI.md` files that point to the map, `regras.md`, and three subfolders with `contexto.md` files |
| `exemplos/marca/` | Fictional example: a brand kit for the "Café Serra Azul" coffee roaster (visual identity, writing tone, SVG logo, one file per client) |
| `exemplos/turma/` | Fictional example: a beginner Excel class (students in a CSV file, one page per lesson, rules) |
| `mapa.py` | Updates the tree in `AGENTS.md` and checks the folder for a map over the limit (60 lines), a subfolder without `contexto.md`, a broken link, or a `CLAUDE.md`/`GEMINI.md` file that fails to point to the map |
| `mesma-pergunta.sh` | Asks Claude Code, Codex, and Gemini (Antigravity) the same question in the same folder using their subscriptions, and saves the answers side by side in `provas/` |
| `provas/` | The actual AI responses for both examples |
| `tests/` | 8 tests for `mapa.py` (`python3 -m unittest`) |

## The idea in 4 rules

1. **Use `AGENTS.md` as a map.** Leave the manual out of it. It tells the AI what's in each subfolder and where to look for each type of question. Keep it short (60-line limit).
2. **Give each subfolder its own `contexto.md`** describing what's there, when to read it, and which rules apply.
3. **Let the model navigate the prompts on its own.** The AI opens only what the question calls for.
4. **Keep the memory in the folder.** Switch AIs, open the same folder, and keep getting answers.

`CLAUDE.md` (Claude Code) and `GEMINI.md` (Gemini) each have a single line: "Read `AGENTS.md`." Codex already reads
`AGENTS.md` directly. That gives all of them one shared map.

## Sharing with your team

The folder is just a folder. Put it in a synced folder (Google Drive, OneDrive, Dropbox) and give access to the people who need it:
each person opens their local copy in their own AI. Give readers read access and map maintainers edit access. Run
`python3 mapa.py conferir <pasta>` after making changes to keep the map up to date.

## The process, from start to finish

| # | Step | Command | Who does it |
|---|---|---|---|
| 1 | Copy the template to your folder | `cp -r modelo ~/minha-pasta-agente` | 🧠 you (or the AI with your approval) |
| 2 | Sort your files into subfolders (`documentos/`, `modelos/`, `registros/`; create others as needed) | — | 🧠 you + 🤖 AI |
| 3 | Write a `contexto.md` for each subfolder (what's there, when to read it, rules) | — | 🧠 you + 🤖 AI |
| 4 | Update the folder tree in the map and run the checker | `python3 mapa.py atualizar ~/minha-pasta-agente` | ⚙️ script |
| 5 | Fix the issues the checker reports until it prints `APROVADO` | `python3 mapa.py conferir ~/minha-pasta-agente` | ⚙️ script + 🧠 you |
| 6 | Open the folder in the AI and ask a question | `cd ~/minha-pasta-agente && claude` (or `codex`, `agy`) | 🤖 AI |
| 7 | (Optional) Prove that different AIs give the same answer | `bash mesma-pergunta.sh ~/minha-pasta-agente "sua pergunta"` | ⚙️ script + 🤖 AIs |
| 8 | Run the checker again whenever you change the folder | `python3 mapa.py atualizar ~/minha-pasta-agente` | ⚙️ script |

## Technical setup

**Prerequisites:** Python 3.8+ (standard library only), bash, and at least one terminal-based AI: Claude Code (`claude`),
Codex (`codex`), or Antigravity (`agy`, for Gemini). Tested on Linux with Python 3.12 on 11/12/2026.

```bash
git clone https://github.com/inematds/pasta-vira-agente
cd pasta-vira-agente
python3 -m unittest                      # 8 checker tests
python3 mapa.py conferir exemplos/marca  # APROVADO
python3 mapa.py conferir exemplos/turma  # APROVADO
```

**`mapa.py`**
- `conferir <pasta> [--teto N]`: prints `APROVADO` (exits with 0) or `REPROVADO` with a list of issues (exits with 1).
- `atualizar <pasta>`: rewrites the tree between `<!-- arvore:inicio -->` and `<!-- arvore:fim -->` in `AGENTS.md` and runs the checker.

**`mesma-pergunta.sh <pasta> "<pergunta>" [nome]`**
- Runs `claude -p` (read-only tools), `codex exec -s read-only --skip-git-repo-check -`, and `agy -p --mode plan`
  (model set in `GEMINI_MODELO`, default `gemini-4-neon-medium`), each with a `TEMPO` timeout (300 s) and stdin closed.
- Skips an AI with `SEM_CLAUDE=1`, `SEM_CODEX=1`, or `SEM_GEMINI=1`. Everything runs through each AI's subscription without using an API.
- Output: `provas/<nome>/{claude,codex,gemini}.md`, `resumo.txt` (exit code and runtime), and `lado-a-lado.md`.

**Tests (`tests/test_mapa.py`)** cover a valid folder passing, missing `AGENTS.md`, a map over the limit, a subfolder
without `contexto.md`, a broken link, a `CLAUDE.md` that fails to point to the map, `atualizar` writing the tree, and all
three examples in the kit passing.

Testing limits are documented in [LIMITES.md](LIMITES.md).

## Related projects from INEMA

- [cerebro-com-portaria](https://github.com/inematds/cerebro-com-portaria): a folder that serves as a brain for multiple agents,
  with a gatekeeper that checks each new fact before it goes in. Use it when the folder receives outside data.
- This kit is the step before that: organize the folder and the map so any AI can navigate them.

Free and open content from [INEMA.CLUB](https://inema.club).
