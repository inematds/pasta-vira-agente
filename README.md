# Pasta vira agente — sua pasta organizada com um mapa curto vira o agente

[![Sua pasta vira o agente](guia/assets/banner.jpg)](https://inematds.github.io/pasta-vira-agente/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Um kit grátis que transforma uma pasta comum no seu "agente". Você organiza os arquivos em subpastas, põe na raiz um
mapa curto (`AGENTS.md`) e um `contexto.md` em cada subpasta. Aí abre a pasta no Claude Code, no Codex ou no Gemini, e
a IA lê o mapa, vai só aonde a pergunta pede e responde com os seus arquivos. Serve para quem quer uma IA que conhece o
seu trabalho sem montar enxame de agentes nem assinar dez ferramentas. Precisa de uma dessas IAs e de Python 3 para o
conferidor.

- 📖 Guia (o que é e em que ordem montar): **https://inematds.github.io/pasta-vira-agente/guia/**
- 🛠️ Construir do zero, passo a passo: **[PLAYBOOK.md](PLAYBOOK.md)**
- Python 3 só com a biblioteca padrão. Sem servidor, sem API, sem instalar pacote.

## Comece pela sua IA

Cole na sua IA (Claude Code ou Codex). Ela explica antes e não muda nada sem o seu sim:

```text
Leia o repositório https://github.com/inematds/pasta-vira-agente (o README, a pasta modelo/ e o mapa.py). Me explique em linguagem simples a ideia: uma pasta organizada com um mapa curto no AGENTS.md e um contexto.md em cada subpasta, para qualquer IA achar sozinha o que precisa. Depois me pergunte em que eu trabalho e onde ficam hoje os meus arquivos (documentos, modelos de texto, clientes, alunos, casos). Não mude nada antes do meu sim. Com o meu sim: copie a pasta modelo/ para um lugar que eu escolher, me ajude a separar os meus arquivos nas subpastas certas, escreva o contexto.md de cada uma com as minhas regras, rode o mapa.py para conferir e me mostre o resultado. No fim, me faça uma pergunta de teste sobre a pasta e responda lendo só o que o mapa indica.
```

---

## O que vem no kit

| Peça | O que faz |
|---|---|
| `modelo/` | A pasta-agente pronta para copiar: `AGENTS.md` (mapa), `CLAUDE.md` e `GEMINI.md` de 1 linha apontando para o mapa, `regras.md` e três subpastas com `contexto.md` |
| `exemplos/marca/` | Exemplo fictício: kit de marca da torrefação "Café Serra Azul" (identidade, tom de escrita, logo SVG, um arquivo por cliente) |
| `exemplos/turma/` | Exemplo fictício: turma de Excel básico (alunos em CSV, uma página por aula, regras) |
| `mapa.py` | Atualiza a árvore no `AGENTS.md` e confere a pasta: mapa acima do teto (60 linhas), subpasta sem `contexto.md`, link quebrado, `CLAUDE.md`/`GEMINI.md` que não aponta para o mapa |
| `mesma-pergunta.sh` | Faz a mesma pergunta, na mesma pasta, ao Claude Code, ao Codex e ao Gemini (Antigravity), pela assinatura, e grava as respostas lado a lado em `provas/` |
| `provas/` | As respostas reais das IAs nos dois exemplos |
| `tests/` | 8 testes do `mapa.py` (`python3 -m unittest`) |

## A ideia em 4 regras

1. **O `AGENTS.md` é um mapa, não um manual.** Diz o que tem em cada subpasta e onde ler para cada tipo de pergunta. Curto (teto de 60 linhas).
2. **Cada subpasta tem o seu `contexto.md`**: o que tem ali, quando ler, as regras daquela parte.
3. **Não mande os prompts para o modelo; deixe o modelo navegar pelos prompts.** A IA só abre o que a pergunta pede.
4. **A memória fica na pasta, não na IA.** Trocou de IA, abriu a mesma pasta, a resposta continua.

`CLAUDE.md` (Claude Code) e `GEMINI.md` (Gemini) têm uma linha só: "leia o `AGENTS.md`". O Codex já lê o `AGENTS.md`
direto. Assim existe um mapa só para todas.

## Compartilhar com a equipe

A pasta é só uma pasta. Ponha-a numa pasta sincronizada (Google Drive, OneDrive, Dropbox) e dê acesso a quem precisa:
cada pessoa abre a cópia local na IA dela. Quem só lê recebe permissão de leitura; quem mantém o mapa, de edição. Rode
`python3 mapa.py conferir <pasta>` depois de mexer, para o mapa não ficar desatualizado.

## O processo, do início ao fim

| # | Passo | Comando | Quem faz |
|---|---|---|---|
| 1 | Copiar o modelo para a sua pasta | `cp -r modelo ~/minha-pasta-agente` | 🧠 você (ou a IA com o seu sim) |
| 2 | Separar os seus arquivos nas subpastas (`documentos/`, `modelos/`, `registros/`; crie outras se precisar) | — | 🧠 você + 🤖 IA |
| 3 | Escrever o `contexto.md` de cada subpasta (o que tem, quando ler, regras) | — | 🧠 você + 🤖 IA |
| 4 | Atualizar a árvore do mapa e conferir | `python3 mapa.py atualizar ~/minha-pasta-agente` | ⚙️ script |
| 5 | Corrigir o que o conferidor apontar até sair `APROVADO` | `python3 mapa.py conferir ~/minha-pasta-agente` | ⚙️ script + 🧠 você |
| 6 | Abrir a pasta na IA e perguntar | `cd ~/minha-pasta-agente && claude` (ou `codex`, `agy`) | 🤖 IA |
| 7 | (Opcional) Provar que IAs diferentes respondem igual | `bash mesma-pergunta.sh ~/minha-pasta-agente "sua pergunta"` | ⚙️ script + 🤖 IAs |
| 8 | Toda vez que mexer na pasta, conferir de novo | `python3 mapa.py atualizar ~/minha-pasta-agente` | ⚙️ script |

## Instalação técnica

**Pré-requisitos:** Python 3.8+ (só biblioteca padrão), bash, e pelo menos uma IA de terminal: Claude Code (`claude`),
Codex (`codex`) ou Antigravity (`agy`, para o Gemini). Testado em Linux, Python 3.12, em 11/12/2026.

```bash
git clone https://github.com/inematds/pasta-vira-agente
cd pasta-vira-agente
python3 -m unittest                      # 8 testes do conferidor
python3 mapa.py conferir exemplos/marca  # APROVADO
python3 mapa.py conferir exemplos/turma  # APROVADO
```

**`mapa.py`**
- `conferir <pasta> [--teto N]`: imprime `APROVADO` (sai 0) ou `REPROVADO` com a lista de problemas (sai 1).
- `atualizar <pasta>`: reescreve a árvore entre `<!-- arvore:inicio -->` e `<!-- arvore:fim -->` no `AGENTS.md` e confere.

**`mesma-pergunta.sh <pasta> "<pergunta>" [nome]`**
- Roda `claude -p` (só ferramentas de leitura), `codex exec -s read-only --skip-git-repo-check -` e `agy -p --mode plan`
  (modelo em `GEMINI_MODELO`, padrão `gemini-4-neon-medium`), cada um com teto `TEMPO` (300 s) e stdin fechado.
- Pula uma IA com `SEM_CLAUDE=1`, `SEM_CODEX=1` ou `SEM_GEMINI=1`. Tudo pela assinatura de cada IA; nenhuma API.
- Saída: `provas/<nome>/{claude,codex,gemini}.md`, `resumo.txt` (código e tempo) e `lado-a-lado.md`.

**Testes (`tests/test_mapa.py`)** cobrem: pasta boa aprova, falta `AGENTS.md`, mapa acima do teto, subpasta sem
`contexto.md`, link quebrado, `CLAUDE.md` que não aponta para o mapa, `atualizar` escreve a árvore, e os três exemplos
do kit aprovam.

Limites do que foi testado: [LIMITES.md](LIMITES.md).

## Relacionados no INEMA

- [cerebro-com-portaria](https://github.com/inematds/cerebro-com-portaria): uma pasta-cérebro para vários agentes, com
  uma portaria que confere cada fato novo antes de ele entrar. Use quando a pasta recebe dados de fora.
- Este kit é o passo anterior: organizar a pasta e o mapa para qualquer IA navegar.

Conteúdo aberto e gratuito do [INEMA.CLUB](https://inema.club).
