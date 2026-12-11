#!/usr/bin/env bash
# mesma-pergunta.sh — faz a MESMA pergunta, na MESMA pasta, a várias IAs (pela assinatura,
# nunca por API) e grava as respostas lado a lado em provas/.
#
# Uso: bash mesma-pergunta.sh <pasta> "<pergunta>" [nome-da-prova]
# IAs: claude -p (Claude Code), codex exec (Codex), agy -p (Gemini pelo Antigravity), se instaladas.
# Desligar uma: SEM_CLAUDE=1, SEM_CODEX=1, SEM_GEMINI=1. Teto por IA: TEMPO=300 (segundos).
set -u
PASTA="$(cd "${1:?uso: mesma-pergunta.sh <pasta> \"<pergunta>\" [nome]}" && pwd)"
PERGUNTA="${2:?falta a pergunta}"
NOME="${3:-$(basename "$PASTA")}"
TEMPO="${TEMPO:-300}"
KIT="$(cd "$(dirname "$0")" && pwd)"
SAIDA="$KIT/provas/$NOME"
mkdir -p "$SAIDA"
PROMPT="Você está nesta pasta. Comece lendo o AGENTS.md (o mapa) e só abra o que a pergunta pede. Não altere nenhum arquivo. Responda em português, curto, citando os arquivos que leu.

Pergunta: $PERGUNTA"
printf '%s\n' "$PERGUNTA" > "$SAIDA/pergunta.txt"

roda() { # nome comando...
  local ia="$1"; shift
  local t0=$(date +%s)
  ( cd "$PASTA" && timeout "$TEMPO" "$@" < /dev/null ) > "$SAIDA/$ia.md" 2> "$SAIDA/$ia.err"
  local rc=$?
  echo "$ia: código $rc em $(( $(date +%s) - t0 ))s" | tee -a "$SAIDA/resumo.txt"
}

: > "$SAIDA/resumo.txt"
if [ -z "${SEM_CLAUDE:-}" ] && command -v claude >/dev/null; then
  roda claude claude -p "$PROMPT" --allowedTools "Read,Glob,Grep" --permission-mode default
fi
if [ -z "${SEM_CODEX:-}" ] && command -v codex >/dev/null; then
  t0=$(date +%s)
  ( cd "$PASTA" && printf '%s' "$PROMPT" | timeout "$TEMPO" codex exec -s read-only --skip-git-repo-check \
      -o "$SAIDA/codex.md" - > "$SAIDA/codex.log" 2> "$SAIDA/codex.err" )
  echo "codex: código $? em $(( $(date +%s) - t0 ))s" | tee -a "$SAIDA/resumo.txt"
fi
if [ -z "${SEM_GEMINI:-}" ] && command -v agy >/dev/null; then
  roda gemini agy -p "$PROMPT" --mode plan --model "${GEMINI_MODELO:-gemini-4-neon-medium}"
fi

# caminhos absolutos viram relativos (não expor a sua máquina)
for f in "$SAIDA"/*.md; do sed -i "s|file://$PASTA/||g; s|$PASTA/||g" "$f"; done

# lado a lado
{
  echo "# Mesma pergunta, mesma pasta, IAs diferentes"
  echo; echo "**Pasta:** \`$(basename "$PASTA")/\` · **Pergunta:** $PERGUNTA"; echo
  for ia in claude codex gemini; do
    [ -s "$SAIDA/$ia.md" ] || continue
    echo "## $ia"; echo; cat "$SAIDA/$ia.md"; echo
  done
} > "$SAIDA/lado-a-lado.md"
find "$SAIDA" -name '*.err' -empty -delete
echo "gravado: $SAIDA/lado-a-lado.md"
