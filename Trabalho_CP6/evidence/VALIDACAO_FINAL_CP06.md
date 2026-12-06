# Relatório de Validação Final — CP06
## Projeto TVSI 2026/27 — T08 — Grupo 5

- **Data da auditoria:** 2026-12-06
- **Repositório oficial:** `https://github.com/Eduardomfdias/TVSI_2627.git`
- **Branch de trabalho:** `main`
- **Commit base auditado:** `29d459122ec933fc76150952feafd2c75a57f109` (`CP06: Relatorio_CP6.md com correções ao relatório Word e capítulo CP06`)

---

## 1. Estado do Git (Inicial vs. Final)

- **Estado inicial pré-sincronização:** local `main` em `10eec642d36cdb1bb9a20719542bf30bce1cd9d3` (CP05, sem `Trabalho_CP6/`), `git status` limpo.
- **Sincronização autorizada pelo utilizador:** `git fetch origin` + `git merge --ff-only origin/main` → `29d459122ec933fc76150952feafd2c75a57f109`, `git status` limpo.
- **Estado final após correções:** árvore de trabalho com alterações exclusivamente documentais (sem commits nem pushes executados):
  - **Modificados (8):**
    - `README.md`
    - `Trabalho_CP6/AI_DISCLOSURE.md`
    - `Trabalho_CP6/CP6_pendentes.md`
    - `Trabalho_CP6/Relatorio_CP6.md`
    - `Trabalho_CP6/Relatorio_Final_rascunho.md`
    - `Trabalho_CP6/csv_import/LEIA-ME.md`
    - `Trabalho_CP6/evidence/coverage_valores_esperados.txt`
    - `Trabalho_CP6/evidence/verificacao_consistencia.txt`
  - **Criados (3):**
    - `Trabalho_CP6/MANIFEST_ENTREGA_CP06.md`
    - `Trabalho_CP6/evidence/RELATORIO_CORRECOES_CP06.md`
    - `Trabalho_CP6/evidence/VALIDACAO_FINAL_CP06.md`

---

## 2. Ficheiros Preservados (Integridade Verificada por SHA-256)

Nenhum ficheiro da baseline, código-fonte, suites congeladas, resultados `.results.json`, workbooks ou checkpoints anteriores (`Trabalho_CP1/`–`Trabalho_CP5/`, `MANIFEST_ENTREGA.md`, `historico/`) foi alterado.

| Artefacto | SHA-256 Verificado | Estado |
|---|---|---|
| `TVSI_T08_Students_B1.0/app/shipping.py` | `693d5db56573f0458c99d8ab00073cb99400133c40d3f3eb5294033aa8029077` | Intacto (igual a `sha256_before.txt` e `sha256_after.txt`) |
| `TVSI_T08_Students_B1.0/app/run_cases.py` | `36e1f23173dbf7c4e187910e65e1e02c7bcdea963c8f1b4b68425f60eb36c293` | Intacto (igual a `sha256_before.txt` e `sha256_after.txt`) |
| `TVSI_T08_Students_B1.0/app/human_cases.json` | `ffe07ffc79ef6d516abea5dc63c63c77f1bdd7904d36ed2e599fafc9b2486120` | Intacto |
| `TVSI_T08_Students_B1.0/app/ai_candidates.json` | `d526115a176803dca2d3c547072b46af615b4a6b4f2927b6cd11d710e02e2f81` | Intacto |
| `TVSI_T08_Students_B1.0/TestResults_T08_Template.xlsx` | `b9165a30a2889c2d35b761d1d296c8e04b32c9c25ebf56cde8d22f89c82e7c69` | Intacto (baseline restaurada a 22-11-2026) |
| `Trabalho_CP2/human_cases.json` | `18d6d52445c09afaef1e8fd8d3509f0bb040d3d32d6e44359aa843ff707d7fca` | Intacto (igual a `Trabalho_CP6/baseline_humana/human_cases.json`) |
| `Trabalho_CP4/final_cases.json` | `31714bcb90702751107b21a27cc77d0a7f62d59ef158c6ae415b6ba42e6d1ffd` | Intacto (igual a `RUN-CP6/suites/final_cases.json`) |
| `Trabalho_CP6/gap_cases_cp6.json` | `ed992e9e310368fd7b7ccb6598fc01b8e2612308ae53be7f9292815ecb354ef3` | Intacto (igual a `sha256_desenho_congelado.txt` e `RUN-CP6`) |
| `Trabalho_CP6/gap_cases_cp6.design.json` | `229af60f64b8923ad266f80cf9470ae39a33d5b91e9e9f9012f10167f5f7ec26` | Intacto (igual a `sha256_desenho_congelado.txt`) |
| `Trabalho_CP6/TestResults_T08_CP06_template.xlsx` | `d889e813f69904d6eb7a36c7c9abac2cc8821dcc487b93481657e072711056ad` | Intacto (workbook oficial, commit `78709cb`) |
| `Trabalho_CP6/TestResults_T08_CP06.xlsx` | `3b3e13d7717abdd59e1ef82d561eec1e7d34196bc55551b6e64f483a73d6175b` | Intacto (workbook de apoio) |

---

## 3. Scripts e Verificações Executadas

| Verificação | Comando / Método | Resultado |
|---|---|---|
| Consistência global CP06 | `/usr/bin/python3 Trabalho_CP6/tools/verificacao_consistencia.py` | **CONSISTENTE** (28/28 verificações `OK`; saída em `evidence/verificacao_consistencia.txt`) |
| Contagem de palavras do relatório | `len(corpo.split())` (Python) e `wc -w` entre os marcadores do corpo de `Relatorio_Final_rascunho.md` | **1828 palavras** (idêntico nos dois métodos; dentro do intervalo 1600–2000) |
| Paridade workbook oficial vs. 6 CSVs | Script `openpyxl` (`data_only=True`) vs. `Trabalho_CP6/csv_import/layout_professor/*.csv` | **0 divergências** (Test Cases: 59, Executions: 185, Defects: 10, Static Review: 5, Technique: 25, Coverage links: 95) |
| Fórmulas e valores cacheados de `Coverage` | Inspeção XML (`calcPr`) + `openpyxl` (`data_only=False` e `data_only=True`) | **`fullCalcOnLoad="1"`**, 0 erros de fórmula, 0 flags `Check IDs / duplicate`; R01–R08 = `24/24, 25/25, 17/17, 12/12, 7/7, 5/5, 5/5, 0/0` |
| Severidade original `DEF-03` | Inspeção da folha `Defects` em ambos os workbooks | **`Crítica` preservada** em `TestResults_T08_CP06_template.xlsx` e `TestResults_T08_CP06.xlsx` |
| Existência das evidências do Anexo A | Verificação de filesystem em 19 caminhos referenciados | **19/19 existentes** (0 em falta) |
| Integridade de hashes SHA-256 | Cálculo SHA-256 sobre baseline, suites congeladas, RUN-CP6 e workbooks | **100% conforme** |

---

## 4. Estado dos Artefactos Principais

- **Workbook oficial (`Trabalho_CP6/TestResults_T08_CP06_template.xlsx`):** identificado e reconciliado. Fórmulas recalculadas em LibreOffice a 06-12-2026 (commit `78709cb`) com valores cacheados gravados e `fullCalcOnLoad="1"`. Nesta máquina não existe LibreOffice instalado (sem novo recálculo local); o Microsoft Excel ainda não foi utilizado (confirmação visual opcional pendente — tarefa #3). Workbook de apoio (`TestResults_T08_CP06.xlsx`) preservado sem criar um terceiro workbook concorrente.
- **Relatório (`Trabalho_CP6/Relatorio_Final_rascunho.md`):** corrigido (R08, delimitação T6 H-01..H-12 vs. H-01..H-16, remoção de nota editorial em §7, distinção realizado/revisto/validado/pendente) e reconciliado com **1828 palavras** no corpo.
- **Declaração de IA (`Trabalho_CP6/AI_DISCLOSURE.md`):** âmbito uniformizado para CP01–CP06; 5 papéis explicitados; divergência charter vs. `Executions` (Érica Moreira vs. Beatriz Barbosa) documentada como pendente de confirmação nominal; obrigatoriedade de confirmação individual explícita.
- **DOCX / PDF e paginação:** **inexistente no repositório**; não há `pandoc` nem `libreoffice` disponíveis nesta máquina. Geração do `.docx` e validação visual das 4–6 páginas (excluindo anexos) permanecem **pendentes** (tarefa #6).
- **Manifesto e ZIP:** `Trabalho_CP6/MANIFEST_ENTREGA_CP06.md` criado com hashes SHA-256 reais e regras de inclusão/exclusão; `MANIFEST_ENTREGA.md` preservado como registo histórico do CP04. **ZIP definitivo CP06 NÃO gerado** devido a pendências bloqueantes abaixo.

---

## 5. Pendências e Bloqueios (Critérios de Aceitação por Cumprir)

O CP06 está **documentalmente saneado para revisão/feedback**, mas **AINDA NÃO PRONTO para entrega final fechada** (critérios de aceitação #6, #11 e #13 por cumprir):

1. **Bloqueio — Confirmação nominal das contribuições individuais (Critério #6, `CP6_pendentes.md` #5):** falta confirmação escrita de cada membro sobre a sua linha em `AI_DISCLOSURE.md` e §7, incluindo reconciliação definitiva da divisão de revisão/validação dos candidatos IA entre Érica Moreira e Beatriz Barbosa.
2. **Bloqueio — Geração do `.docx` e validação visual de paginação 4–6 páginas (Critério #11, `CP6_pendentes.md` #6):** não existe ficheiro `.docx` no repositório nem ferramenta de renderização local.
3. **Pendência — Reprodução cruzada noutra máquina (`CP6_pendentes.md` #2):** pendente de execução por Érica Moreira (prazo 12/12).
4. **Pendência — Revisão pós-feedback docente de 9/12 (`CP6_pendentes.md` #1):** aguarda feedback de 9/12 (prazo 13/12).
5. **Pendência — Guião e ensaio da apresentação de 15 min (`CP6_pendentes.md` #4):** prazo 15/12.
6. **Pendência opcional — Confirmação visual do workbook oficial no Microsoft Excel (`CP6_pendentes.md` #3):** prazo 13/12.
7. **Bloqueio — Commit autorizado e geração do ZIP definitivo + `.sha256` (Critério #13, `CP6_pendentes.md` #6):** executar apenas após fecho dos itens bloqueantes acima e autorização de commit.

---

## Atualização pós-commit — 6 de dezembro de 2026

Esta secção regista a auditoria pós-commit executada após a publicação das correções documentais da secção anterior (que permanece intacta como registo histórico pré-commit).

- **Commit de reconciliação documental publicado:** `6d5a900a00d3f01186514a76697f7512d6520f2e` (`docs(cp06): audit and reconcile report, AI disclosure, workbook notes, README, and pre-delivery manifest`), sobre o commit de origem CP06 `29d459122ec933fc76150952feafd2c75a57f109`.
- **Verificação remota (`origin/main`):** confirmada em `2026-12-06` via `git ls-remote origin main` → `6d5a900a00d3f01186514a76697f7512d6520f2e	refs/heads/main`.
- **11 ficheiros incluídos no commit `6d5a900`:**
  1. `README.md`
  2. `Trabalho_CP6/AI_DISCLOSURE.md`
  3. `Trabalho_CP6/CP6_pendentes.md`
  4. `Trabalho_CP6/MANIFEST_ENTREGA_CP06.md`
  5. `Trabalho_CP6/Relatorio_CP6.md`
  6. `Trabalho_CP6/Relatorio_Final_rascunho.md`
  7. `Trabalho_CP6/csv_import/LEIA-ME.md`
  8. `Trabalho_CP6/evidence/RELATORIO_CORRECOES_CP06.md`
  9. `Trabalho_CP6/evidence/VALIDACAO_FINAL_CP06.md`
  10. `Trabalho_CP6/evidence/coverage_valores_esperados.txt`
  11. `Trabalho_CP6/evidence/verificacao_consistencia.txt`
- **Correções documentais adicionais efetuadas na auditoria pós-commit (ainda não commitadas, aguardando autorização para futuro commit de fecho):**
  - Atualização de `Trabalho_CP6/MANIFEST_ENTREGA_CP06.md` para remover referências pré-commit e distinguir `29d4591` (origem CP06), `6d5a900` (reconciliação documental publicada em `origin/main`) e futuro commit de fecho.
  - Precisão forense sobre o recálculo do workbook oficial `TestResults_T08_CP06_template.xlsx` em `csv_import/LEIA-ME.md`, `evidence/coverage_valores_esperados.txt`, `CP6_pendentes.md`, `AI_DISCLOSURE.md` e `README.md`: o `.xlsx` possui `docProps/app.xml` = `Microsoft Excel Compatible / Openpyxl 3.1.5`, `calcPr fullCalcOnLoad="1"` e valores cacheados gravados (`24/24..0/0`); embora o commit `78709cb` atribua o cálculo ao LibreOffice, não existe log nem versão do LibreOffice arquivados no repositório, nem abertura/validação visual no Microsoft Excel.
  - Criação de `Trabalho_CP6/CONFIRMACAO_CONTRIBUICOES_CP06.md` (formulário em branco para confirmação escrita dos 4 membros e resolução da divergência Érica Moreira / Beatriz Barbosa) e `Trabalho_CP6/INSTRUCOES_REPRODUCAO_CRUZADA.md` (guia de execução de `RUN-CP6X` para Érica Moreira).
  - Registo integral da auditoria pós-commit em `Trabalho_CP6/evidence/RELATORIO_AUDITORIA_POS_COMMIT_CP06.md`.
- **Pendências que permanecem abertas (o CP06 NÃO está fechado nem pronto para entrega final):**
  1. Confirmação escrita individual dos 4 membros e resolução nominal da divergência Érica Moreira vs. Beatriz Barbosa (`CONFIRMACAO_CONTRIBUICOES_CP06.md`, `CP6_pendentes.md` #5) — **bloqueante**.
  2. Geração do relatório Word (`.docx`) e validação visual de paginação (4–6 páginas excluindo anexos) (`CP6_pendentes.md` #6) — **bloqueante**.
  3. Reprodução cruzada noutra máquina por Érica Moreira (`RUN-CP6X-*`, `INSTRUCOES_REPRODUCAO_CRUZADA.md`, `CP6_pendentes.md` #2) — **pendente de execução**.
  4. Revisão do relatório pós-feedback docente de 9/12 (`CP6_pendentes.md` #1) e ensaio individual dos 4 membros para a apresentação de 15 min (`CP6_pendentes.md` #4) — **pendente**.
  5. Abertura e validação visual do workbook oficial no Microsoft Excel (`CP6_pendentes.md` #3) — **pendente**.
  6. Futuro commit de fecho autorizado e geração/verificação do ZIP definitivo (`TVSI_T08_Grupo5_CP06.zip` + `.sha256`) (`CP6_pendentes.md` #6) — **bloqueante**.
