# CP06 — Correções pendentes até 15/12/2026 · Grupo 5

## 1. Correções que faltam

Os responsáveis seguem os papéis do charter e o plano do CP05. Podem ser trocados pelo grupo, mas nenhuma tarefa fica sem nome.

| # | Correção | Responsável | Prazo | Critério de conclusão |
|---|---|---|---|---|
| 1 | Rever o rascunho do relatório depois do feedback de 9/12 | Eduardo Dias (coordena; todos reveem a sua secção) | 13/12 | Comentários do docente tratados um a um; corpo com 4–6 páginas; números iguais aos da secção 3 deste ficheiro |
| 2 | Reprodução cruzada noutra máquina | Érica Moreira | 12/12 | `demo.sh` e as suites `final_cases` e `gap_cases_cp6` executadas noutra máquina em Python 3.10+, num run novo (`RUN-CP6X-…`) com ENVIRONMENT, SHA-256 e exit codes; resultados iguais caso a caso ou diferenças explicadas |
| 3 | Fechar o workbook | Beatriz Barbosa | 13/12 | Excel aberto, recalculado e com a tabela Coverage igual a `evidence/coverage_valores_esperados.txt`; sem erros de fórmula; se for usado o Excel do professor: CSV de `csv_import/layout_professor/` importados em `TestResults_T08_Template_alargado.xlsx` (ver `csv_import/LEIA-ME.md`) |
| 4 | Guião da apresentação de 15 min | Todos (Eduardo, Rui, Érica e Beatriz) | 15/12 | Diapositivos com a sequência T08 do `DEMO.md`; cada membro reproduz e explica o seu caso sem ajuda; ensaio cronometrado ≤ 15 min |
| 5 | Rever a secção 7 (contribuições) e a matriz do `AI_DISCLOSURE.md` | Cada membro sobre a sua linha; consolida Rui Carneiro | 13/12 | Cada membro confirma por escrito que a sua linha está correta |
| 6 | Versão Word do relatório, commit e ZIP de entrega | Eduardo Dias | 15/12 | `.docx` gerado a partir do `.md` revisto; branch e commits feitos; ZIP e `.sha256` gerados e testados; `diff -rq` da baseline só com os 2 `.results.json` |
| 7 | Registar no Git que o desenho F-31..F-49 foi commitado em `main` (`6f82aab`) e não num branch `cp06` | Eduardo Dias | 13/12 | Nota no README ou na mensagem de commit. A ordem desenho → validação → execução já está provada pelo commit e pelos SHA-256 |

## 2. Nota de correção do erro de âmbito do CP05

O plano do CP05 (Relatorio_CP5.md, tabela 7) tinha como **P0** "Resolver os quatro defeitos confirmados na aplicação — correção em `shipping.py`" e como **P1** "100% PASS nas suites … exit code 0". **As duas prioridades foram retiradas.** O enunciado diz que o grupo está a testar software fornecido e não a desenvolvê-lo, e o pacote exige manter o objeto de teste inalterado ("Keep the supplied test object unchanged"). Corrigir `shipping.py` destruiria as evidências dos defeitos e confundiria o papel de quem testa com o de quem desenvolve.

No CP06, `shipping.py` e `run_cases.py` não foram alterados: o SHA-256 é igual antes e depois do RUN-CP6. Os quatro defeitos continuam abertos e reproduzíveis. O sucesso do trabalho mede-se pela qualidade do desenho (partições, fronteiras, oráculo independente e revisão crítica da IA), das evidências (runs com ID único, ambiente, hashes e reproduções) e dos relatórios, e não pelo número de PASS. Um exit code 1 é o resultado esperado quando a suite deteta defeitos reais.

O `Relatorio_CP5.md` não foi alterado, porque é histórico já entregue. A correção fica registada aqui e no relatório final (secções 1 e 4).

## 3. Verificação de consistência

Feita automaticamente em 05-12-2026 (`evidence/verificacao_consistencia.txt`), comparando o relatório, os `.results.json` e o workbook:

| Verificação | Relatório | Fonte | Estado |
|---|---|---|---|
| Humana | 17 / 11 PASS / 6 FAIL | `human_cases_cp4.RUN-CP5-20261122-212810.results.json` | OK |
| IA original | 12 / 10 / 2 | `ai_candidates.RUN-CP5-20261122-212810.results.json` | OK |
| Final | 30 / 20 / 10 | `final_cases.RUN-CP6-20261205-183401.results.json` | OK |
| Lacunas F-31..F-49 | 19 / 10 / 9 | `gap_cases_cp6.RUN-CP6-20261205-183401.results.json` | OK |
| Controlos P-BR05 e P-ROB | 9 PASS | `process/*.json` | OK |
| Executions do workbook (RUN-CP6) | 58 linhas, mesmos veredictos | `TestResults_T08_CP06.xlsx` | OK |
| Outputs observados no workbook | iguais aos `.results.json` | idem | OK (0 divergências) |
| Regressão final CP05 → CP06 | sem divergências | `comparacao_cp5.txt` | OK |
| Cobertura R01..R08 (24, 25, 17, 12, 7, 5, 5, 0; 95 ligações executadas) | secção 6 | `evidence/coverage_valores_esperados.txt` (simulação das fórmulas) | OK. **Falta confirmar no Excel** (tarefa 3) |
| Palavras do corpo do relatório | 2299 (2198 sem tabelas) | `wc -w` entre os marcadores do corpo | Dentro do intervalo 2000–2600 |
| Baseline do docente | só os 2 `.results.json` diferem | `diff -rq …_nao_mexer …B1.0 -x .DS_Store` | OK (ver secção 4) |

## 4. Verificação final da baseline (05-12-2026)

Ver `evidence/diff_baseline_final.txt`.
