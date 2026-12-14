# CP06 — Correções pendentes até 15/12/2026 · Grupo 5

## 1. Correções que faltam

Os responsáveis seguem os papéis do charter e o plano do CP05. Podem ser trocados pelo grupo, mas nenhuma tarefa fica sem nome.

| # | Correção | Responsável | Prazo | Critério de conclusão |
|---|---|---|---|---|
| 1 | Rever o rascunho do relatório depois do feedback de 9/12 | Eduardo Dias (coordena; todos reveem a sua secção) | 13/12 | Comentários do docente tratados um a um; corpo com 4–6 páginas; números iguais aos da secção 3 deste ficheiro |
| 2 | Reprodução cruzada noutra máquina | Érica Moreira | 12/12 | Seguir `Trabalho_CP6/INSTRUCOES_REPRODUCAO_CRUZADA.md`: executar `final_cases` e `gap_cases_cp6` noutra máquina em Python 3.10+, num run novo (`RUN-CP6X-…`) com `ENVIRONMENT.txt`, SHA-256 antes/depois, resultados e exit codes; resultados iguais caso a caso ou diferenças explicadas |
| 3 | Validação visual do workbook oficial no Microsoft Excel | Beatriz Barbosa | 13/12 | No commit `78709cb` (06-12-2026) os valores cacheados de `Coverage` (`24/24, 25/25, 17/17, 12/12, 7/7, 5/5, 5/5, 0/0`) e `fullCalcOnLoad="1"` foram gravados em `TestResults_T08_CP06_template.xlsx` (`docProps/app.xml`: `Openpyxl 3.1.5`; mensagem de commit atribui cálculo a LibreOffice sem log/versão arquivados; 0 divergências face aos CSV). O Microsoft Excel ainda não foi utilizado: abrir no Excel, confirmar recálculo sem erros e registar validação visual |
| 4 | Guião e ensaio individual da apresentação de 15 min | Todos (Eduardo, Rui, Érica e Beatriz) | 15/12 | Diapositivos com a sequência T08 do `DEMO.md`; cada um dos 4 membros demonstra individualmente capacidade de reproduzir e explicar os seus casos sem ajuda (o ensaio de 05-12 não comprova capacidade individual); ensaio cronometrado ≤ 15 min |
| 5 | Confirmar por escrito a secção 7 (contribuições) e a matriz do `AI_DISCLOSURE.md` | Cada membro sobre a sua linha; consolida Rui Carneiro | 13/12 | Preencher e assinar `Trabalho_CP6/CONFIRMACAO_CONTRIBUICOES_CP06.md`: cada membro confirma por escrito a sua linha, incluindo reconciliação nominal entre Érica Moreira e Beatriz Barbosa sobre a revisão/validação dos candidatos IA face ao charter |
| 6 | Versão Word (`.docx`), validação de paginação (4–6 pág.), commit de fecho e ZIP definitivo | Eduardo Dias | 15/12 | `.docx` gerado a partir do `.md` revisto com corpo de 4–6 páginas (excluindo anexos) confirmado visualmente; futuro commit de fecho autorizado (após `6d5a900`); ZIP definitivo (`TVSI_T08_Grupo5_CP06.zip`) + `.sha256` gerados, testados e reconciliados com manifesto definitivo (sem `_nao_mexer` nem `historico/`) |

## 2. Nota de correção do erro de âmbito do CP05

O plano do CP05 (Relatorio_CP5.md, tabela 7) tinha como **P0** "Resolver os quatro defeitos confirmados na aplicação — correção em `shipping.py`" e como **P1** "100% PASS nas suites … exit code 0". **As duas prioridades foram retiradas.** O enunciado diz que o grupo está a testar software fornecido e não a desenvolvê-lo, e o pacote exige manter o objeto de teste inalterado ("Keep the supplied test object unchanged"). Corrigir `shipping.py` destruiria as evidências dos defeitos e confundiria o papel de quem testa com o de quem desenvolve.

No CP06, `shipping.py` e `run_cases.py` não foram alterados: o SHA-256 é igual antes e depois do RUN-CP6. Os quatro defeitos continuam abertos e reproduzíveis. O sucesso do trabalho mede-se pela qualidade do desenho (partições, fronteiras, oráculo independente e revisão crítica da IA), das evidências (runs com ID único, ambiente, hashes e reproduções) e dos relatórios, e não pelo número de PASS. Um exit code 1 é o resultado esperado quando a suite deteta defeitos reais.

O `Relatorio_CP5.md` não foi alterado, porque é histórico já entregue. A correção fica registada aqui e no Anexo B do relatório final.

## 3. Verificação de consistência

Reexecutada automaticamente em 09-12-2026 com `tools/verificacao_consistencia.py` (saída em `evidence/verificacao_consistencia.txt`), comparando o relatório, os `.results.json` (incluindo a execução individual de Rui Carneiro `RUN-CP6-RUI-20261209-095500`) e os dois workbooks (`TestResults_T08_CP06_template.xlsx`, o oficial, e `TestResults_T08_CP06.xlsx`, o de apoio). Operador do RUN-CP5: Eduardo Dias (confirmado a 06-12-2026, igual ao workbook entregue no CP05 em `Trabalho_CP5/entregue/`); validação dos resultados por Eduardo Dias, Érica Moreira e Beatriz Barbosa (confirmação nominal individual ainda pendente na tarefa 5):

| Verificação | Relatório | Fonte | Estado |
|---|---|---|---|
| Humana | 17 / 11 PASS / 6 FAIL | `human_cases_cp4.RUN-CP5-20261122-212810.results.json` | OK |
| IA original | 12 / 10 / 2 | `ai_candidates.RUN-CP5-20261122-212810.results.json` | OK |
| Suite humana original (a) H-01..H-16 | 16 / 10 / 6 | `human_cases_cp4.RUN-CP5-20261122-212810.results.json` sem H-ENV | OK |
| Final | 30 / 20 / 10 | `final_cases.RUN-CP6-20261205-183401.results.json` | OK |
| Lacunas F-31..F-49 | 19 / 10 / 9 | `gap_cases_cp6.RUN-CP6-20261205-183401.results.json` | OK |
| Controlos P-BR05 e P-ROB | 9 PASS | `process/*.json` | OK |
| Executions do workbook (RUN-CP6 + RUN-CP6-RUI) | 58 linhas Eduardo (Py 3.12.16) + 49 linhas Rui (Py 3.9.6); total 234 linhas, mesmos veredictos | `TestResults_T08_CP06_template.xlsx` e `TestResults_T08_CP06.xlsx` | OK |
| Outputs observados no workbook | iguais aos `.results.json` | idem | OK (0 divergências) |
| Regressão final CP05 → CP06 | sem divergências | `comparacao_cp5.txt` | OK |
| Cobertura R01..R08 (24/24, 25/25, 17/17, 12/12, 7/7, 5/5, 5/5, 0/0; 95 ligações executadas; R08 documental) | secção 6 | `TestResults_T08_CP06_template.xlsx` (valores cacheados gravados com `fullCalcOnLoad="1"`, commit `78709cb`, sem log LibreOffice arquivado) e `evidence/coverage_valores_esperados.txt` | OK nos valores; validação visual no Microsoft Excel pendente (tarefa 3) |
| Palavras do corpo do relatório | 1872 | `wc -w` e `len(corpo.split())` entre os marcadores do corpo | OK — dentro do limite revisto de 1600–2000 (adenda: feedback do docente) |
| Baseline do docente | só os 2 `.results.json` diferem | `diff -rq …_nao_mexer …B1.0 -x .DS_Store` | OK (ver secção 4) |

## 4. Adenda: feedback do docente CP01–CP04 (aplicada no CP06)

| Ponto | Onde foi tratado |
|---|---|
| Suite humana original congelada como artefacto separado | `baseline_humana/` (cópia de `Trabalho_CP2/human_cases.json`, commit `54ec4d3` de 30/10, anterior a `5f9567e` de 8/11, SHA-256 no README). As camadas (a)/(b)/(c) estão no relatório §3, na coluna "Rules / objective" da folha Test Cases e na DEMO |
| Relatório mais curto | Corpo com 1872 palavras; tabelas do workbook não repetidas; correções a checkpoints anteriores no Anexo B |
| PASS de teste IA não valida o oráculo | Relatório §3 (parágrafo a negrito) e §5; DEMO, bloco final com a frase-chave |
| Sem hipóteses de causa | Pesquisa nos documentos CP06 sem ocorrências. No workbook, as linhas REV-01..03 da folha Static Review (herdadas do CP02 e que citavam a implementação) foram reescritas só com o texto das BR |

**Ficheiros de auditoria da raiz:** movidos com `git mv` para `historico/` a 05-12-2026 (decisão do grupo). Ficam no Git e **não entram no ZIP** do CP06:

- `historico/AUDITORIA_FINAL_ENTREGA.md`
- `historico/AUDITORIA_FINAL_ENTREGA_CP05.md`
- `historico/FECHO_FINAL_CP04.md`
- `historico/RELATORIO_AUDITORIA_FINAL_ENTREGA_CP04.md`
- `historico/Relatorio_Consolidado.md`
- `historico/relatorio.CP4.md`

O `README.md` foi atualizado para apontar para `historico/`. O `MANIFEST_ENTREGA.md` é um registo do CP04 e mantém os caminhos antigos.

## 5. Verificação final da baseline (05-12-2026)

Ver `evidence/diff_baseline_final.txt`.
