# Relatório de Auditoria Pós-Commit — CP06
## Projeto TVSI 2026/27 — T08 — Grupo 5

---

## A. Identificação

- **Repositório:** `https://github.com/Eduardomfdias/TVSI_2627.git`
- **Branch:** `main`
- **HEAD inicial da auditoria:** `6d5a900a00d3f01186514a76697f7512d6520f2e`
- **Commit de referência obrigatório:** `6d5a900a00d3f01186514a76697f7512d6520f2e` (confirmado publicado em `origin/main` via `git ls-remote origin main`)
- **Commit de origem CP06 anterior:** `29d459122ec933fc76150952feafd2c75a57f109`
- **Data da auditoria:** 2026-12-06
- **Ambiente da auditoria:** macOS, `/usr/bin/python3` com `openpyxl`; **sem** `libreoffice`/`soffice`, `pandoc`, `python-docx`, `pdftoppm`, `gs`, `reportlab` ou `weasyprint` instalados.

---

## B. Alterações Efetuadas

| Ficheiro | Alteração | Justificação | Evidência |
|---|---|---|---|
| `Trabalho_CP6/MANIFEST_ENTREGA_CP06.md` | Removidas referências ao estado pré-commit `6d5a900`; distinguidos explicitamente: (1) commit de origem CP06 `29d4591`, (2) commit de reconciliação documental `6d5a900` publicado em `origin/main` e (3) futuro commit de fecho; mantido estatuto de manifesto pré-entrega (ZIP não gerado); tabela SHA-256 recalculada sobre todos os ficheiros elegíveis. | Cumprir §3 do plano pós-commit e eliminar informação pré-commit apresentada como atual. | `git rev-parse HEAD`, `git ls-remote origin main`, cálculo SHA-256 em Python. |
| `Trabalho_CP6/evidence/VALIDACAO_FINAL_CP06.md` | Preservado intacto o registo pré-commit e acrescentada a secção `Atualização pós-commit — 6 de dezembro de 2026` com o commit `6d5a900`, confirmação remota em `origin/main`, lista dos 11 ficheiros, correções adicionais e pendências abertas. | Cumprir §4 sem apagar o histórico de validação anterior. | `git show --stat 6d5a900`, `git ls-remote origin main`. |
| `Trabalho_CP6/csv_import/LEIA-ME.md`, `Trabalho_CP6/evidence/coverage_valores_esperados.txt`, `Trabalho_CP6/CP6_pendentes.md`, `Trabalho_CP6/AI_DISCLOSURE.md`, `README.md` | Corrigida a formulação sobre o recálculo do workbook oficial `TestResults_T08_CP06_template.xlsx` para refletir estritamente a evidência forense: o XML do `.xlsx` foi gravado por `Openpyxl 3.1.5` (`docProps/app.xml`, `2026-12-06T16:15:13Z`) com valores cacheados gravados (`24/24..0/0`) e `calcPr fullCalcOnLoad="1"`; o commit `78709cb` atribui o cálculo a LibreOffice, mas **não existe log nem versão do LibreOffice arquivados no repositório**, nem abertura/validação visual no Microsoft Excel. Atualizadas referências cruzadas em `README.md` (distinção entre manifesto histórico CP04, pré-entrega CP06 e futuro manifesto definitivo do ZIP) e `CP6_pendentes.md` (#2, #3, #4, #5, #6). | Cumprir §7.1 e §9: não confundir simulação/valores cacheados gravados por `openpyxl`, recálculo LibreOffice sem log arquivado e validação visual no Microsoft Excel. | Inspeção direta de `docProps/app.xml`, `docProps/core.xml` e `xl/workbook.xml` de `TestResults_T08_CP06_template.xlsx`. |
| `Trabalho_CP6/CONFIRMACAO_CONTRIBUICOES_CP06.md` *(novo)* | Criado formulário em branco para confirmação escrita individual dos 4 membros e pedido específico dirigido a Érica Moreira e Beatriz Barbosa para esclarecimento da divisão entre classificação/revisão de IA (`CP1.md`) e supervisão/validação de `RUN-AI`/`F-17..F-30` (`Executions.csv`). | Cumprir §5.1 e §5.2 sem fabricar confirmações nem escolher arbitrariamente uma versão. | Cruzamento de `Trabalho_CP1/CP1.md` e `Executions.csv`. |
| `Trabalho_CP6/INSTRUCOES_REPRODUCAO_CRUZADA.md` *(novo)* | Criado guia passo a passo para Érica Moreira executar `RUN-CP6X-*` numa segunda máquina (Python 3.10+, cópia limpa de `app/`, `ENVIRONMENT.txt`, SHA-256 antes/depois, resultados e exit codes) e checklist de preparação individual da apresentação pelos 4 elementos. | Cumprir §8 mantendo a reprodução cruzada como pendente sem inventar resultados. | `Trabalho_CP6/CP6_pendentes.md` #2 e #4; `Trabalho_CP6/DEMO.md`. |
| `Trabalho_CP6/evidence/RELATORIO_AUDITORIA_POS_COMMIT_CP06.md` *(novo)* | Criado o presente relatório formal da auditoria pós-commit. | Cumprir §11. | Este documento. |

---

## C. Verificações Executadas

- **Suites protegidas e baseline:** `shipping.py` (`693d5db5…`), `run_cases.py` (`36e1f231…`), `human_cases.json` (`ffe07ffc…`), `ai_candidates.json` (`d526115a…`), suite humana congelada `H-01..H-16` (`18d6d524…`), `final_cases.json` (`31714bcb…`), `gap_cases_cp6.json` (`ed992e9e…`) — **100% preservados sem qualquer alteração**.
- **Resultados históricos (`.results.json`, `Trabalho_CP1/`–`Trabalho_CP5/`, `RUN-CP6-20261205-183401/`):** **100% preservados sem qualquer alteração**.
- **Workbooks (`TestResults_T08_CP06_template.xlsx` oficial; `TestResults_T08_CP06.xlsx` apoio):**
  - 6 folhas obrigatórias presentes (`Test Cases`, `Executions`, `Defects`, `Static Review`, `Coverage`, `Technique`).
  - Paridade com os 6 CSVs em `csv_import/layout_professor/`: **0 divergências** (59, 185, 10, 5, 25, 95 linhas).
  - `Coverage` valores cacheados gravados (`fullCalcOnLoad="1"`, 0 erros de fórmula, 0 flags): R01 `24/24`, R02 `25/25`, R03 `17/17`, R04 `12/12`, R05 `7/7`, R06 `5/5`, R07 `5/5`, R08 `0/0` (documental, não apresentado como 100%).
  - `Defects`: `DEF-01` (Alta), `DEF-02` (Média-Alta), **`DEF-03` (Crítica preservada)**, `DEF-04` (Alta); `DATA-01..03` preservados.
  - Ressalva forense registada: `docProps/app.xml` = `Openpyxl 3.1.5` (sem log/versão LibreOffice arquivados; Microsoft Excel não utilizado).
- **Script de consistência (`tools/verificacao_consistencia.py`):** **28/28 verificações `OK` → `RESULTADO GLOBAL: CONSISTENTE`** (corpo do relatório: **1828 palavras**, limite 1600–2000).
- **Relatório principal (`Trabalho_CP6/Relatorio_Final_rascunho.md`):** cumpre os 13 pontos de conteúdo em Markdown (sem notas editoriais, R08 documental, T6 `H-01..H-12` delimitado, DEF-01..04 abertos, `DEF-03` Crítica, 1828 palavras). **Versão `.docx` inexistente** e **paginação 4–6 páginas não validada** (sem `pandoc`/`libreoffice`/`python-docx` no ambiente).
- **Declaração de IA (`Trabalho_CP6/AI_DISCLOSURE.md`):** âmbito `CP01–CP06`, 5 papéis distintos, divergência Érica/Beatriz formalmente assinalada como pendente, formulário `CONFIRMACAO_CONTRIBUICOES_CP06.md` criado em branco.
- **Manifesto (`Trabalho_CP6/MANIFEST_ENTREGA_CP06.md`):** atualizado para refletir `29d4591` → `6d5a900` (publicado) → futuro commit de fecho; `MANIFEST_ENTREGA.md` (CP04) preservado intacto.
- **ZIP final e SHA-256:** **não gerados** devido às pendências bloqueantes listadas na Secção D.

---

## D. Classificação das Pendências

| # | Pendência | Classificação | Responsável |
|---|---|---|---|
| 1 | Referências pré-commit em `MANIFEST_ENTREGA_CP06.md` e `VALIDACAO_FINAL_CP06.md` | **Resolvida** | Auditoria pós-commit |
| 2 | Precisão forense sobre recálculo LibreOffice vs. `Openpyxl 3.1.5` e Excel | **Resolvida** *(validação visual no Excel permanece pendente)* | Auditoria pós-commit / Beatriz Barbosa |
| 3 | Confirmação escrita individual dos 4 membros e resolução da divergência Érica/Beatriz (`CONFIRMACAO_CONTRIBUICOES_CP06.md`, `CP6_pendentes.md` #5) | **Bloqueante para entrega** *(Pendente de confirmação humana)* | Todos (Érica e Beatriz em especial; consolida Rui Carneiro) |
| 4 | Geração do relatório Word (`.docx`) e validação visual de paginação 4–6 páginas excluindo anexos (`CP6_pendentes.md` #6) | **Bloqueante para entrega** *(Pendente de execução)* | Eduardo Dias |
| 5 | Reprodução cruzada noutra máquina (`RUN-CP6X-*`, `INSTRUCOES_REPRODUCAO_CRUZADA.md`, `CP6_pendentes.md` #2) | **Pendente de execução** | Érica Moreira |
| 6 | Abertura e validação visual do workbook oficial `TestResults_T08_CP06_template.xlsx` no Microsoft Excel (`CP6_pendentes.md` #3) | **Pendente de execução** | Beatriz Barbosa |
| 7 | Revisão do relatório após feedback docente de 9/12 (`CP6_pendentes.md` #1) | **Pendente de confirmação humana** | Eduardo Dias / Todos |
| 8 | Ensaio individual dos 4 elementos para a apresentação de 15 min (`CP6_pendentes.md` #4) | **Pendente de execução** | Todos |
| 9 | Futuro commit de fecho autorizado, geração do ZIP definitivo (`TVSI_T08_Grupo5_CP06.zip`), cálculo/reconfirmação `.sha256` e manifesto definitivo (`CP6_pendentes.md` #6) | **Bloqueante para entrega** *(Pendente de execução)* | Eduardo Dias |

---

## E. Integridade Git

- **Commit base publicado:** `6d5a900a00d3f01186514a76697f7512d6520f2e` (`main` = `origin/main`).
- **Commits / pushes executados nesta auditoria:** **nenhum** (conforme regra de segurança).
- **Ficheiros modificados localmente (7):**
  - `README.md`
  - `Trabalho_CP6/AI_DISCLOSURE.md`
  - `Trabalho_CP6/CP6_pendentes.md`
  - `Trabalho_CP6/MANIFEST_ENTREGA_CP06.md`
  - `Trabalho_CP6/csv_import/LEIA-ME.md`
  - `Trabalho_CP6/evidence/VALIDACAO_FINAL_CP06.md`
  - `Trabalho_CP6/evidence/coverage_valores_esperados.txt`
- **Ficheiros criados localmente (3):**
  - `Trabalho_CP6/CONFIRMACAO_CONTRIBUICOES_CP06.md`
  - `Trabalho_CP6/INSTRUCOES_REPRODUCAO_CRUZADA.md`
  - `Trabalho_CP6/evidence/RELATORIO_AUDITORIA_POS_COMMIT_CP06.md`
- **Confirmação de artefactos protegidos:** `git diff` confirma **zero alterações** em `TVSI_T08_Students_B1.0/`, `shipping.py`, `run_cases.py`, suites congeladas, `.results.json`, workbooks `.xlsx`, `Trabalho_CP1/`–`Trabalho_CP5/`, `MANIFEST_ENTREGA.md` e `historico/`.

---

## F. Parecer Final

**Classificação: NÃO APTO PARA ENTREGA**

**Justificação objetiva (com base nos critérios de aceitação §12):**
Embora a consistência técnica e documental em Markdown esteja integralmente saneada (`28/28 OK`, `1828` palavras, baseline e evidências históricas intactas, manifesto pré-entrega e validação pós-commit reconciliados), permanecem por cumprir três critérios obrigatórios de aceitação para a entrega final:
1. **Relatório Word (`.docx`) inexistente e paginação 4–6 páginas não validada** (não há `.docx` no repositório nem renderizador local).
2. **Confirmações nominais individuais pendentes** — incluindo a resolução formal da divergência Érica Moreira vs. Beatriz Barbosa (`CONFIRMACAO_CONTRIBUICOES_CP06.md` ainda por assinar).
3. **ZIP final (`TVSI_T08_Grupo5_CP06.zip`) e `.sha256` não gerados nem testados** (bloqueados até fecho dos dois itens anteriores e da reprodução cruzada `RUN-CP6X`, salvo autorização expressa do grupo).
