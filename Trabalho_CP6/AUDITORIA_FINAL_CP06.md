# Auditoria Final Controlada e Prontidão para Entrega — CP06
## Projeto TVSI 2026/27 — T08 — Grupo 5

- **Data da auditoria:** 2026-12-09 (atualização pré-publicação em 2026-12-14 após integração de `769ebf0`)
- **Repositório:** `https://github.com/Eduardomfdias/TVSI_2627.git` (`main`, HEAD base `769ebf04833f920b2565d612b55f91a4f406840d`)
- **Âmbito:** Revisão controlada do CP06 após adição da execução individual de Rui Carneiro (`RUN-CP6-RUI-20261209-095500`), verificação de integridade dos workbooks, contribuições individuais, matriz de conformidade de requisitos e avaliação de prontidão para submissão final.

---

## A. Executive Summary

A entrega do CP06 apresenta **integridade técnica, rastreabilidade e consistência documental sólidas** após a integração da execução individual de Rui Carneiro (`RUN-CP6-RUI-20261209-095500`, 49 testes reais: 30 PASS / 19 FAIL, 0 divergências face ao run oficial `RUN-CP6-20261205-183401`). O script `verificacao_consistencia.py` confirma **34/34 verificações `OK` (`RESULTADO GLOBAL: CONSISTENTE`)**, todos os 185 registos históricos de `Executions` foram preservados intactos (0 diferenças face ao commit `de99f23`), e a baseline `TVSI_T08_Students_B1.0/` permanece 100% inalterada.

Contudo, o pacote **NÃO está ainda pronto para submissão final** (`NOT READY FOR FINAL DELIVERY`), porque permanecem abertos requisitos obrigatórios que dependem de ação humana externa: confirmações nominais assinadas pelos 4 membros (`CONFIRMACAO_CONTRIBUICOES_CP06.md`, incluindo reconciliação Érica/Beatriz), geração do relatório `.docx` com validação visual de 4–6 páginas, reprodução cruzada em Python 3.10+ por Érica Moreira, validação visual no Microsoft Excel por Beatriz Barbosa, revisão pós-feedback de 9/12 e geração/teste do ZIP definitivo com `.sha256`.

---

## B. Rui's Individual Testing Contribution

Inspeção direta dos ficheiros reais em `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/`:

| Verificação | Evidência Inspecionada | Resultado |
|---|---|---|
| Identificação do tester | `ENVIRONMENT.txt` (`Tester: Rui Carneiro (pg63791)`), `RUN_SUMMARY.md`, `Executions` linhas 190–238 | **OK** |
| Consistência de data e Run ID | `RUN_ID`, `ENVIRONMENT.txt` (`2026-12-09T09:53:54Z`), nomes dos `.results.json` (`RUN-CP6-RUI-20261209-095500`) | **OK** |
| Suite `final_cases.json` | `results/final_cases.RUN-CP6-RUI-20261209-095500.results.json` (`build=T08-B1.0`, `n=30`, `20 PASS / 10 FAIL`, exit code `1`) | **OK** |
| Suite `gap_cases_cp6.json` | `results/gap_cases_cp6.RUN-CP6-RUI-20261209-095500.results.json` (`build=T08-B1.0`, `n=19`, `10 PASS / 9 FAIL`, exit code `1`) | **OK** |
| Total de registos e veredictos | **49 execuções** (`30 PASS / 19 FAIL`, 0 BLOCKED) | **OK** |
| Reprodução de `DEF-01..DEF-04` | `DEF-01` (`H-07`, `F-40`, `F-43`), `DEF-02` (`H-03`), `DEF-03` (`H-10`, `H-12`, `H-13`, `F-18`, `F-29`, `F-36..39`, `F-41..42`), `DEF-04` (`H-14`, `F-19`, `F-30`, `F-46`); 0 sintomas novos | **OK** |
| Comparação face a `RUN-CP6-20261205-183401` | `comparacao_run_eduardo.txt` — **0 divergências** em 49 casos | **OK** |
| Integridade da baseline (SHA-256) | `sha256_before.txt` == `sha256_after.txt`; `shipping.py` (`693d5db5…`) e `run_cases.py` (`36e1f231…`) intactos | **OK** |

### Distinção de Ambiente e Conformidade BR-06 (`Python 3.10+`)
- **Ambiente da máquina de Rui Carneiro:** macOS `26.7.3` (`25G342`, `arm64`), `/usr/bin/python3` = **`Python 3.9.6`** (único interpretador instalado; **não satisfaz** o requisito BR-06 de Python 3.10+, limitação explicitamente declarada em `ENVIRONMENT.txt`, `RUN_SUMMARY.md`, `Executions` e `Relatorio_Final_rascunho.md`).
- **Distinção clara:**
  1. **Executados pessoalmente por Rui (Python 3.9.6):** 49 testes funcionais (`final_cases` 30 + `gap_cases_cp6` 19) com 0 divergências face ao run 3.12.16.
  2. **Validados anteriormente em ambiente conforme (Python 3.12.16):** `RUN-CP5-20261122-212810` (humana 17, IA 12, final 30) e `RUN-CP6-20261205-183401` (final 30, gap cases 19, controlos de processo `P-BR05-01..04` e `P-ROB-01..05` 9/9 PASS), operados por Eduardo Dias.
  3. **Ainda pendentes de execução em Python 3.10+ numa segunda máquina:** reprodução cruzada `RUN-CP6X-*` por Érica Moreira (`CP6_pendentes.md` #2, `INSTRUCOES_REPRODUCAO_CRUZADA.md`), ou eventual reexecução do Rui caso instale Python 3.10+.

---

## C. Workbook Integrity

Verificação programática direta de `TestResults_T08_CP06_template.xlsx` (oficial), `TestResults_T08_CP06.xlsx` (apoio, 11 colunas) e `csv_import/layout_professor/Executions.csv`:

- **Registos de Rui Carneiro:** 49 linhas presentes nas linhas 190–238 em ambos os workbooks e em `Executions.csv`, com `Tester` identificando explicitamente `Rui Carneiro`, outputs observados idênticos aos `.results.json` (0 divergências) e todas as 49 referências de evidência apontando para ficheiros existentes.
- **Preservação histórica:** comparação célula a célula das linhas 5–189 (185 execuções anteriores) de `TestResults_T08_CP06_template.xlsx` contra o commit `de99f23` → **0 diferenças**.
- **Total de execuções:** **234** (`185` históricas + `49` de Rui Carneiro) em ambos os workbooks e em `Executions.csv` (**0 divergências** entre `Executions.csv` e `TestResults_T08_CP06_template.xlsx`).
- **Estrutura, fórmulas e cobertura:** 6 folhas obrigatórias (`Test Cases`, `Executions`, `Defects`, `Static Review`, `Coverage`, `Technique`), tabelas Excel preservadas em todas as folhas, `calcPr fullCalcOnLoad="1"`, valores cacheados de `Coverage` intactos (`R01: 24/24`, `R02: 25/25`, `R03: 17/17`, `R04: 12/12`, `R05: 7/7`, `R06: 5/5`, `R07: 5/5`, `R08: 0/0` documental), severidade original **Crítica** de `DEF-03` preservada na folha `Defects`.
- **Limitação mantida:** abertura e validação visual no Microsoft Excel ainda não ocorreram (`CP6_pendentes.md` #3).

---

## D. Individual Contributions

Consistência verificada entre `Relatorio_Final_rascunho.md` (§7), `Relatorio_CP6.md` (§11.10), `AI_DISCLOSURE.md` (§2 e §4), `CP6_pendentes.md` e `Executions`:

- **Eduardo Dias (`pg61456`):** coordenação, charter, reposição da baseline, operação de `RUN-CP5` e `RUN-CP6` (Python 3.12.16, incluindo 9 controlos de processo), preparação do workbook e demo; pendentes revisão pós-9/12, `.docx`, confirmação escrita e ZIP final.
- **Rui Carneiro (`pg63791`):** desenho da suite humana (com Eduardo), rastreabilidade do workbook e pacote CP05, validação nominal das expectativas `F-31..F-49` (05-12-2026), **execução individual de 49 casos** no `RUN-CP6-RUI-20261209-095500` (09-12-2026) e produção das respetivas evidências/atualização documental; pendente consolidação da confirmação escrita dos 4 membros.
- **Érica Moreira (`pg65641`):** revisão estática `REV-03`; figura nos registos históricos na supervisão de `RUN-AI` e validação de `H-01..H-16` (CP04) e `RUN-CP5`; pendentes reprodução cruzada em Python 3.10+ (`RUN-CP6X`), demo `DEF-04`/`AI-09` e confirmação escrita (incluindo esclarecimento face ao charter).
- **Beatriz Barbosa (`pg63744`):** caracterização de defeitos e `REV-04`; figura nos registos históricos na validação de `RUN-AI`, `F-17..F-30` (CP04) e `RUN-CP5`; pendentes validação visual do workbook no Microsoft Excel, demo `DEF-03` e confirmação escrita (incluindo esclarecimento da divisão com Érica).
- Nenhum outro membro é creditado com as execuções de Rui Carneiro.

---

## E. Requirements Compliance Matrix

| Requirement | Evidence | Status | Missing action |
|---|---|---|---|
| **Baseline / test object unchanged** (`shipping.py`, `run_cases.py`, `human_cases.json`, `ai_candidates.json`) | `sha256_before.txt`, `sha256_after.txt`, `evidence/diff_baseline_final.txt`, verificação SHA-256 direta | **COMPLIANT** | Nenhuma |
| **Charter & static review (BR-01..BR-08)** | `Trabalho_CP1/CP1.md`, folha `Static Review` (5 registos sem hipóteses de causa) | **COMPLIANT** | Nenhuma |
| **Frozen human suite (≥12) separated from AI & later additions** | `Trabalho_CP2/human_cases.json` == `Trabalho_CP6/baseline_humana/human_cases.json` (`18d6d524…`, commit `54ec4d3`), camadas (a)/(b)/(c) | **COMPLIANT** | Nenhuma |
| **AI candidate review (accept/revise/reject) & equal-sized comparison (T6)** | Folha `Technique`, `t6_comparacao.md`, `Relatorio_Final_rascunho.md` §3 e §5 (`H-01..H-12` vs. `AI-01..AI-12`) | **COMPLIANT** | Nenhuma |
| **Independent oracle & human validation of gap cases (`F-31..F-49`)** | `Trabalho_CP5/tools/oracle.py`, `validacao_gap_cases.md` (Rui Carneiro, 05-12-2026), `sha256_desenho_congelado.txt` | **COMPLIANT** | Nenhuma |
| **Executions in compliant Python 3.10+ & reproducible evidence** | `RUN-CP5-20261122-212810` e `RUN-CP6-20261205-183401` (Python 3.12.16, 9/9 controlos de processo PASS); `RUN-CP6-RUI-20261209-095500` (49 casos em Python 3.9.6 com 0 divergências) | **PARTIALLY COMPLIANT** | Executar reprodução cruzada `RUN-CP6X-*` em Python 3.10+ numa segunda máquina (`CP6_pendentes.md` #2, Érica Moreira) |
| **Rui Carneiro individual test execution** | `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/` (49 testes reais, 30 PASS / 19 FAIL), 49 linhas em `Executions` (linhas 190–238), `verificacao_consistencia.txt` (34/34 OK) | **COMPLIANT** | Nenhuma *(opcional: repetir em Python 3.10+ se instalado na máquina do Rui)* |
| **Defect logging (symptoms only, `DEF-01..04`, `DATA-01..03`, `DEF-03` Crítica)** | Folha `Defects` em ambos os workbooks, `reproducoes_isoladas.txt`, `classificacao_fails_gap.txt` | **COMPLIANT** | Nenhuma |
| **Coverage mapping (R01–R07 executable, R08 documentary) & workbook integrity** | `TestResults_T08_CP06_template.xlsx` (234 execuções, 0 divergências vs. CSV, Coverage `24/24..0/0`, `fullCalcOnLoad="1"`) | **PARTIALLY COMPLIANT** | Abrir e validar visualmente no Microsoft Excel (`CP6_pendentes.md` #3, Beatriz Barbosa) |
| **AI disclosure & confirmed individual contributions** | `Trabalho_CP6/AI_DISCLOSURE.md` (CP01–CP06, 5 papéis), `CONFIRMACAO_CONTRIBUICOES_CP06.md` (ainda em branco) | **PARTIALLY COMPLIANT** | Recolher confirmação escrita dos 4 membros e resolver divisão Érica/Beatriz (`CP6_pendentes.md` #5) |
| **4–6 page final report (excluding appendices) in DOCX/PDF** | `Relatorio_Final_rascunho.md` (1872 palavras no corpo, coerente); existe apenas `Trabalho_CP6/Relatorio_CP6.docx` (versão Word de `Relatorio_CP6.md`, adicionada em `769ebf0`, destinada a colar no documento cumulativo) — **não existe ainda o `.docx` final de 4–6 páginas gerado a partir de `Relatorio_Final_rascunho.md`** | **NON-COMPLIANT** | Incorporar feedback de 9/12, gerar o `.docx` final a partir de `Relatorio_Final_rascunho.md` e validar visualmente 4–6 páginas excluindo anexos (`CP6_pendentes.md` #1 e #6) |
| **15-minute demonstration readiness (each member reproduces & explains)** | `DEMO.md`, `tools/demo.sh`, `demo_ensaio_20261205.txt`, `INSTRUCOES_REPRODUCAO_CRUZADA.md` §4 | **NOT VERIFIED** | Ensaio individual cronometrado ≤ 15 min com os 4 elementos (`CP6_pendentes.md` #4) |
| **Final delivery package (manifest, single ZIP, verified SHA-256)** | `Trabalho_CP6/MANIFEST_ENTREGA_CP06.md` (pré-entrega atualizado); **ZIP definitivo e `.sha256` não gerados** | **NON-COMPLIANT** | Após fecho dos bloqueios e commit autorizado, gerar e testar `TVSI_T08_Grupo5_CP06.zip` + `.sha256` (`CP6_pendentes.md` #6) |

---

## F. Outstanding Issues

1. **Confirmação escrita individual dos 4 membros e divergência Érica/Beatriz** (`CP6_pendentes.md` #5 — *Pendente*, sem prova escrita; preencher `CONFIRMACAO_CONTRIBUICOES_CP06.md`; consolida Rui Carneiro).
2. **Reprodução cruzada em Python 3.10+ noutra máquina** (`CP6_pendentes.md` #2 — *Pendente*, nenhum `RUN-CP6X-*` existe; responsável: Érica Moreira).
3. **Validação visual do workbook oficial no Microsoft Excel** (`CP6_pendentes.md` #3 — *Pendente*, Excel não utilizado; responsável: Beatriz Barbosa).
4. **Revisão do relatório após feedback docente de 9/12** (`CP6_pendentes.md` #1 — *Pendente*; coordena Eduardo Dias, todos reveem).
5. **Geração do `.docx` final e validação visual de paginação 4–6 páginas** (`CP6_pendentes.md` #6 — *Pendente/Bloqueante*; responsável: Eduardo Dias).
6. **Ensaio individual da apresentação de 15 minutos** (`CP6_pendentes.md` #4 — *Pendente*; todos os 4 membros).
7. **Commit autorizado, atualização final do manifesto, criação e validação do ZIP definitivo + `.sha256`** (`CP6_pendentes.md` #6 — *Pendente/Bloqueante*; responsável: Eduardo Dias).

---

## G. Git Status

- **Branch:** `main` (base publicada `769ebf04833f920b2565d612b55f91a4f406840d`, integrando `Trabalho_CP6/Relatorio_CP6.docx` via fast-forward)
- **Commits relevantes do CP06:** `6f82aab`, `898eaa1`, `7f48443`, `e36beb2`, `51c3930`, `47545dc`, `7cdf223`, `78709cb`, `29d4591`, `6d5a900`, `de99f23`, `769ebf0`.
- **Ficheiros modificados localmente (12):** `README.md`, `Trabalho_CP6/AI_DISCLOSURE.md`, `Trabalho_CP6/CP6_pendentes.md`, `Trabalho_CP6/MANIFEST_ENTREGA_CP06.md`, `Trabalho_CP6/Relatorio_CP6.md`, `Trabalho_CP6/Relatorio_Final_rascunho.md`, `Trabalho_CP6/TestResults_T08_CP06.xlsx`, `Trabalho_CP6/TestResults_T08_CP06_template.xlsx`, `Trabalho_CP6/csv_import/LEIA-ME.md`, `Trabalho_CP6/csv_import/layout_professor/Executions.csv`, `Trabalho_CP6/evidence/verificacao_consistencia.txt`, `Trabalho_CP6/tools/verificacao_consistencia.py`.
- **Ficheiros novos / não rastreados:** `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/` (13 ficheiros) e `Trabalho_CP6/AUDITORIA_FINAL_CP06.md`.
- **Ficheiros eliminados:** **0**.
- **Correções mínimas aplicadas durante esta auditoria (classificação: Minor):**
  1. `Trabalho_CP6/Relatorio_Final_rascunho.md` (§6): clarificado que "as execuções em Python 3.10+ (BR-06) correram numa só máquina" (evitando contradição com a execução individual do Rui em §4 numa segunda máquina em Python 3.9.6); contagem de palavras uniformizada para **1872** em `CP6_pendentes.md`, `Relatorio_CP6.md` e `README.md`.
  2. `Trabalho_CP6/MANIFEST_ENTREGA_CP06.md`: atualizado o manifesto pré-entrega para incluir `RUN-CP6-RUI-20261209-095500/`, `Relatorio_CP6.docx`, `AUDITORIA_FINAL_CP06.md` (221 ficheiros elegíveis) e os SHA-256 reais atualizados (sem gerar ZIP).
- **Commits/pushes executados:** **nenhum** (preservando todas as alterações locais sem operações destrutivas).

---

## H. Final Recommendation

**NOT READY FOR FINAL DELIVERY**

**Justificação baseada em evidência:**
A componente técnica, a integridade dos workbooks (234 execuções, 0 divergências, histórico intacto), a consistência automática (`34/34 OK`) e a contribuição individual de execução de Rui Carneiro (`RUN-CP6-RUI-20261209-095500`, 49 testes reais) estão **plenamente comprovadas e prontas para a demonstração/revisão de 9 de dezembro**. Contudo, para a **entrega final (15 de dezembro)**, o pacote não pode ser declarado pronto enquanto permanecerem em falta artefactos e validações obrigatórias: o documento `.docx` com paginação 4–6 páginas validada, as confirmações nominais escritas dos 4 elementos (incluindo esclarecimento Érica/Beatriz), a reprodução cruzada em Python 3.10+ por Érica Moreira, a validação visual no Microsoft Excel por Beatriz Barbosa e o arquivo ZIP definitivo com `.sha256` verificado.
