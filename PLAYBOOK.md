# PLAYBOOK — da pasta vazia à pasta-agente funcionando

**🇧🇷 Português** · Guia: https://inematds.github.io/pasta-vira-agente/guia/ · Kit: [README](README.md)

## 1. O que você vai construir

Uma pasta comum que qualquer IA de terminal (Claude Code, Codex, Gemini) entende sozinha: um mapa curto na raiz, um
`contexto.md` em cada subpasta e um conferidor que avisa quando o mapa fica velho. Você pergunta; a IA lê o mapa,
abre só o que a pergunta pede e responde citando os seus arquivos.

```text
você pergunta ──► IA lê AGENTS.md (mapa, ≤ 60 linhas)
                     │  "pergunta sobre cliente → registros/contexto.md"
                     ▼
                  registros/contexto.md (o que tem, regras)
                     │
                     ▼
                  registros/padaria-bom-dia.md ──► resposta citando o arquivo
mapa.py ── confere: teto do mapa · contexto.md em toda subpasta · links · CLAUDE.md/GEMINI.md → AGENTS.md
```

## 2. Antes de começar

- Python 3.8 ou mais novo (só biblioteca padrão) e bash.
- Pelo menos uma IA de terminal pela sua assinatura: Claude Code (`claude`), Codex (`codex`) ou Antigravity (`agy`, Gemini).
- Custo: zero além da assinatura que você já tem (11/12/2026). Nenhuma API.
- Testado em Linux (Ubuntu, arm64), Python 3.12, em 11/12/2026.

## 3. A árvore final

```text
minha-pasta-agente/
├── AGENTS.md        # o mapa: onde ler para cada pergunta + árvore (gerada pelo mapa.py)
├── CLAUDE.md        # 1 linha: "leia o AGENTS.md" (o Claude Code lê este nome)
├── GEMINI.md        # 1 linha: "leia o AGENTS.md" (o Gemini lê este nome)
├── regras.md        # fazer / não fazer
├── documentos/
│   └── contexto.md  # o que tem, quando ler, regras desta parte
├── modelos/
│   └── contexto.md
└── registros/
    └── contexto.md
ferramentas (no kit): mapa.py · mesma-pergunta.sh · tests/test_mapa.py
```

## 4. Passos

### Passo 1 — Pegar o kit
- **Objetivo:** ter o modelo e o conferidor na máquina. **Quem:** 🧠 você.
- **Comando:**
  ```bash
  git clone https://github.com/inematds/pasta-vira-agente
  cd pasta-vira-agente && python3 -m unittest
  ```
- **Conferência:** `python3 -m unittest` → `Ran 8 tests … OK`.

### Passo 2 — Copiar o modelo
- **Objetivo:** criar a sua pasta-agente. **Quem:** 🧠 você.
- **Comando:** `cp -r modelo ~/minha-pasta-agente`
- **Conferência:** `python3 mapa.py conferir ~/minha-pasta-agente` → `APROVADO: minha-pasta-agente/ — mapa com 31 linhas (teto 60)…`

### Passo 3 — Escrever o mapa
- **Objetivo:** o `AGENTS.md` diz onde ler para cada tipo de pergunta. **Quem:** 🧠 você + 🤖 IA.
- **Arquivo** (`AGENTS.md`, o do modelo):
  ```markdown
  # Mapa desta pasta

  Você está numa pasta-agente. Não leia tudo: leia este mapa, ache a subpasta da pergunta
  e leia o `contexto.md` dela antes de abrir qualquer outro arquivo.

  ## Onde ler para cada pergunta
  | Pergunta sobre… | Leia primeiro |
  |---|---|
  | quem somos, o que fazemos | [documentos/contexto.md](documentos/contexto.md) |
  | como escrever um texto, e-mail ou post | [modelos/contexto.md](modelos/contexto.md) |
  | um cliente, aluno ou caso | [registros/contexto.md](registros/contexto.md) |
  | o que pode e o que não pode | [regras.md](regras.md) |

  ## Árvore
  <!-- arvore:inicio -->
  <!-- arvore:fim -->

  Regras: responda só com o que está na pasta; se não achar, diga onde procurou.
  Mapa curto de propósito (teto: 60 linhas, conferido por `mapa.py`).
  ```
- **Prompt para a IA:**
  ```text
  Leia o AGENTS.md desta pasta. Me pergunte em que eu trabalho e que tipo de pergunta eu faço no dia a dia. Proponha as subpastas e a tabela "Onde ler para cada pergunta" com no máximo 8 linhas. Não crie nada antes do meu sim. O mapa precisa ficar com menos de 60 linhas: detalhe vai para o contexto.md de cada subpasta.
  ```
- **Conferência:** `python3 mapa.py conferir ~/minha-pasta-agente` → `APROVADO`.

### Passo 4 — Um `contexto.md` por subpasta
- **Objetivo:** cada parte diz o que tem, quando ler e as regras. **Quem:** 🧠 você + 🤖 IA.
- **Arquivo** (ex.: `registros/contexto.md`):
  ```markdown
  # registros/

  **O que tem:** um arquivo por cliente, aluno ou caso (`nome.md`).
  **Quando ler:** pergunta sobre uma pessoa ou caso.
  **Regras:** abra só o arquivo da pessoa citada; não misture dados de um com outro.
  ```
- **Conferência:** crie uma subpasta sem contexto e veja o conferidor reprovar:
  `mkdir ~/minha-pasta-agente/fotos && python3 mapa.py conferir ~/minha-pasta-agente` →
  `REPROVADO: 1 problema(s)… subpasta sem contexto.md: fotos/` (sai 1). Escreva `fotos/contexto.md` e rode de novo → `APROVADO`.

### Passo 5 — Pôr os seus arquivos e atualizar a árvore
- **Objetivo:** mover os arquivos reais e deixar a árvore do mapa em dia. **Quem:** 🧠 você + ⚙️ script.
- **Comando:** `python3 mapa.py atualizar ~/minha-pasta-agente`
- **Conferência:** saída `árvore atualizada no AGENTS.md` + `APROVADO`; o bloco entre `arvore:inicio` e `arvore:fim` lista as subpastas com o número de arquivos.

### Passo 6 — Perguntar
- **Objetivo:** a IA responde lendo só o que precisa. **Quem:** 🤖 IA.
- **Comando:** `cd ~/minha-pasta-agente && claude` (ou `codex`, ou `agy`).
- **Prompt de teste:** `Me fala dos meus clientes: quem comprou por último e o que cada um prefere? Cite os arquivos que leu.`
- **Conferência:** a resposta cita `AGENTS.md`, o `contexto.md` da subpasta e os arquivos da pergunta; não cita subpastas que não tinham a ver.

### Passo 7 — Provar com IAs diferentes
- **Objetivo:** mesma pergunta, mesma pasta, IAs diferentes. **Quem:** ⚙️ script + 🤖 IAs.
- **Comando:** `bash mesma-pergunta.sh ~/minha-pasta-agente "Me fala dos meus clientes" minha-prova`
- **Conferência:** `provas/minha-prova/resumo.txt` com `código 0` por IA e `provas/minha-prova/lado-a-lado.md` com as respostas.
  Rodado nos dois exemplos do kit em 11/12/2026: ver `provas/marca/` e `provas/turma/`.

## 5. Manutenção

Não há timer: a pasta muda quando você mexe nela. Regra prática: mexeu, rode `python3 mapa.py atualizar <pasta>`. Se
quiser travar, ponha o `conferir` num gancho de `pre-commit` do git (sai 1 quando reprova).

## 6. Quando der errado

- **A IA leu a pasta inteira:** o mapa está longo ou vago. Corte para a tabela "Onde ler" e mande o detalhe para os `contexto.md`.
- **A IA ignorou o mapa:** confira se `CLAUDE.md`/`GEMINI.md` apontam para o `AGENTS.md` (o `mapa.py` reprova se não).
- **`mesma-pergunta.sh` sem a resposta de uma IA:** veja `provas/<nome>/<ia>.err`; a IA pode não estar logada ou passou do `TEMPO`.

## 7. Próximos passos

- Uma pasta por área (marca, turma, financeiro), cada uma com o seu mapa.
- Pasta que recebe dados de fora (e-mail, formulário): conheça o [cerebro-com-portaria](https://github.com/inematds/cerebro-com-portaria).
- Equipe: a pasta numa pasta sincronizada (Drive/OneDrive), com leitura para quem só pergunta.
