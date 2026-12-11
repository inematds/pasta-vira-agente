# Mesma pergunta, mesma pasta, IAs diferentes

**Pasta:** `turma/` · **Pergunta:** Me fala dos meus alunos: quem está com presença baixa e o que cada um quer aprender? Escreva o rascunho de um e-mail para a aluna com menos presença, com um exercício de reposição.

## claude

**Presença baixa** (menos de 3 de 5 aulas, pela regra em `alunos/contexto.md`):

| Aluno | Presenças | O que quer aprender |
|---|---|---|
| Elisa Prado | 1/5 | aprender fórmulas básicas |
| Bruno Costa | 2/5 | montar planilha de estoque |

Os outros estão com presença boa: Ana (5/5, quer organizar o caixa da loja), Carla (4/5, quer controlar os gastos de casa) e Diego (3/5, quer fazer um relatório para o chefe).

**Atenção antes de enviar:** a regra é basear a reposição na aula que a pessoa perdeu (`regras.md`, `sessoes/contexto.md`). Só que o CSV não diz quais aulas a Elisa perdeu, e a pasta só tem as aulas 1 a 3 de um total de 5. Escolhi a Aula 1 porque é a base das fórmulas e combina com o objetivo dela. Confirme se ela perdeu mesmo essa aula. Se não, troque pelo exercício da Aula 2 (`=MÉDIA` e porcentagem).

---

**Rascunho. Não enviar sozinho, a regra manda só escrever.**

> **Para:** elisa@exemplo.test
> **Assunto:** Reposição da Aula 1: células e somas
>
> Oi, Elisa, tudo bem?
>
> Senti sua falta nas aulas. Como você quer aprender fórmulas básicas, preparei uma reposição curta da Aula 1, que é por onde as fórmulas começam.
>
> **O que vimos:** linhas, colunas e células, e a fórmula `=SOMA`.
>
> **Exercício (uns 15 minutos):**
> 1. Numa planilha nova, escreva os dias de segunda a sábado de A2 até A7.
> 2. Em B2:B7, anote as vendas de cada dia de uma lojinha. Pode inventar os valores.
> 3. Em B8, use `=SOMA(B2:B7)` para achar o total da semana.
> 4. Bônus: mude um valor e veja o total se atualizar sozinho.
>
> Me mande a planilha ou traga suas dúvidas na próxima aula. Se tiver dúvida antes, é só responder este e-mail.
>
> Abraço,
> [seu nome]

---

Arquivos que li: `AGENTS.md`, `alunos/contexto.md`, `alunos/alunos.csv`, `regras.md`, `sessoes/contexto.md` e `sessoes/aula-1.md` a `aula-3.md`. Não alterei nenhum arquivo.


## codex

**Presença baixa (menos de 3 de 5 aulas)**

- **Elisa Prado — 1/5.** Quer aprender fórmulas básicas.
- **Bruno Costa — 2/5.** Quer montar uma planilha de estoque.

**Demais alunos**

- **Ana Ribeiro — 5/5.** Quer organizar o caixa da loja.
- **Carla Mendes — 4/5.** Quer controlar os gastos de casa.
- **Diego Alves — 3/5.** Quer fazer um relatório para o chefe.

Fontes: [mapa da turma](AGENTS.md), [critério de presença baixa](alunos/contexto.md) e [dados dos alunos](alunos/alunos.csv).

**Rascunho de e-mail**

**Assunto — Reposição de Excel: praticando a função SOMA**

Oi, Elisa!

Para praticar fórmulas básicas, monte uma planilha com duas colunas, **Dia** e **Vendas**. De segunda a sexta, lance os valores 80, 120, 95, 150 e 105 nas células B2 a B6. Em B7, digite `=SOMA(B2:B6)` para calcular o total da semana. Depois, troque o primeiro valor de 80 para 100 e veja como o total muda. Pode me responder com os dois totais?

Abraço!

Usei o exercício da Aula 1 por combinar com o objetivo da Elisa. O registro informa quantas aulas ela frequentou, sem indicar quais. [Contexto das sessões](sessoes/contexto.md) · [Aula 1](sessoes/aula-1.md) · [Regras da turma](regras.md)

## gemini

### Presença baixa
Pela regra de [alunos/contexto.md](alunos/contexto.md) (menos de 3 de 5 aulas) e os dados de [alunos/alunos.csv](alunos/alunos.csv):
- **Elisa Prado**: 1/5 presenças (menor presença da turma)
- **Bruno Costa**: 2/5 presenças

### O que cada aluno quer aprender
Conforme [alunos/alunos.csv](alunos/alunos.csv):
- **Ana Ribeiro** (5/5): organizar o caixa da loja
- **Bruno Costa** (2/5): montar planilha de estoque
- **Carla Mendes** (4/5): controlar gastos de casa
- **Diego Alves** (3/5): relatório para o chefe
- **Elisa Prado** (1/5): aprender fórmulas básicas

---

### Rascunho de e-mail para Elisa (apenas rascunho, conforme [regras.md](regras.md))

> *Nota: [alunos/alunos.csv](alunos/alunos.csv) informa apenas o total de presenças (1/5), sem indicar qual aula específica Elisa perdeu. Seguindo [regras.md](regras.md) (chamar pelo primeiro nome e basear o material na sessão perdida) e [sessoes/contexto.md](sessoes/contexto.md) (partir do exercício da aula), o rascunho abaixo usa os exercícios de fórmulas básicas das Aulas 1 e 2 ([sessoes/aula-1.md](sessoes/aula-1.md) e [sessoes/aula-2.md](sessoes/aula-2.md)).*

**Para:** elisa@exemplo.test  
**Assunto:** Reposição de fórmulas básicas — Turma de Excel Básico

Olá, Elisa! Tudo bem?

Notei que você conseguiu participar de 1 aula até agora e quis te enviar um exercício rápido de reposição para ajudar no seu objetivo de aprender fórmulas básicas no Excel.

Você pode fazer a partir dos exercícios que trabalhamos em aula:
1. **Aula 1 (`=SOMA`):** monte uma tabela simples com as vendas de uma lojinha ao longo da semana e use `=SOMA` para calcular o total semanal.
2. **Aula 2 (`=MÉDIA` e `%`):** liste seus gastos do mês, calcule o valor médio com `=MÉDIA` e formate como porcentagem (`%`) quanto cada gasto pesa no total.

Se quiser, me responda qual aula você perdeu para eu focar no conteúdo exato (também já vimos `=SE` e formatação condicional na Aula 3). Qualquer dúvida, é só me chamar!

Um abraço,  
Professor

---

### Arquivos lidos
- [AGENTS.md](AGENTS.md)
- [alunos/contexto.md](alunos/contexto.md)
- [alunos/alunos.csv](alunos/alunos.csv)
- [regras.md](regras.md)
- [sessoes/contexto.md](sessoes/contexto.md)
- [sessoes/aula-1.md](sessoes/aula-1.md)
- [sessoes/aula-2.md](sessoes/aula-2.md)
- [sessoes/aula-3.md](sessoes/aula-3.md)

