# LIMITES — o que não deu para testar

Testado em 11/12/2026, Linux arm64, Python 3.12.

| O quê | Situação |
|---|---|
| `mapa.py` + 8 testes | ✅ rodado; os três exemplos do kit aprovam |
| `mesma-pergunta.sh` com Claude Code, Codex e Gemini (Antigravity `agy`, `gemini-4-neon-medium`) | ✅ rodado nos dois exemplos; respostas em `provas/` |
| Gemini pelo **Gemini CLI** (`gemini`) | ❌ não testado: a conta individual usada não entra mais no Gemini CLI; o kit usa o Antigravity (`agy`) |
| ChatGPT (app/web) e Claude/Gemini no navegador, subindo a pasta | ❌ não testado: o kit é de terminal; a mesma pasta pode ser enviada como arquivos, mas não medimos |
| Modelo local (sem internet) | ❌ não testado neste kit: qualquer IA de terminal que leia arquivos e respeite o `AGENTS.md` deve funcionar, sem garantia |
| Windows e macOS | ❌ não testado; `mapa.py` é Python puro; `mesma-pergunta.sh` precisa de bash |
| Pasta sincronizada (Drive/OneDrive) com várias pessoas | ❌ não testado; a orientação do README é texto |
| Respostas iguais | As três IAs deram as mesmas cores, fontes, tom e logo (marca) e os mesmos alunos com presença baixa (turma). O texto muda de IA para IA; o conteúdo, não |
