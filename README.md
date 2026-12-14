# TVSI 2026/27 — Trabalho T08: Desenho de Testes com Assistência de IA

**Universidade do Minho**  
**Mestrado em Engenharia Informática / Tecnologias e Verificação de Sistemas de Informação**  
**Ano Letivo:** 2026/27  
**Trabalho:** T08 — Desenho de Testes com Assistência de IA  
**Grupo:** T08 — Grupo 5  
**Elementos do Grupo:**
- Eduardo Dias (Coordenador / Test Lead)
- Rui Carneiro (Desenhador de Testes & Automação QA)
- Érica Moreira (Revisão IA e Gestão de Evidências)
- Beatriz Barbosa (Analista de Defeitos e Cobertura)

---

## 1. Objetivo do Trabalho

O objetivo deste projeto consiste na aplicação do método de **comparação crítica entre o desenho de testes humano e o desenho assistido por Inteligência Artificial**, tendo como objeto de teste o componente de software `shipping.py` (Build oficial `T08-B1.0`).

O trabalho cobre os seis checkpoints até ao momento (**CP01 a CP06**), preservando integralmente o histórico dos checkpoints anteriores:
- **CP01 (Charter & Environment):** Definição do charter de testes, papéis dos elementos, avaliação de riscos e verificação técnica de ambiente com o teste de fumo `H-ENV`.
- **CP02 (Static Review & Oracle Model):** Revisão estática das regras BR-01 a BR-08, modelação do oráculo independente e desenho/congelamento formal da suite humana (`H-01` a `H-16`) a 30 de outubro de 2026 (commit `54ec4d3`).
- **CP03 (AI Candidate Review & Final Suite Design):** Auditoria crítica dos 12 candidatos de IA (`AI-01` a `AI-12`), identificação de erros de oráculo na IA, expansão para a suite final combinada e demonstração computacional da regra de independência BR-05.
- **CP04 (Test Execution & Evidence Management):** Execução integral das suites em múltiplos interpretadores Python (3.9 e 3.12), gestão de evidências de execução reproduzíveis em `Trabalho_CP4/`, auditoria do workbook Excel, caracterização dos defeitos de implementação (`DEF-01` a `DEF-04`) e dos problemas de dados de IA (`DATA-01` a `DATA-03`), e fecho do pacote CP04.
- **CP05 (Coverage, Findings & Baseline Restoration):** Reposição integral da baseline do docente (`TVSI_T08_Students_B1.0/`), reexecução conforme em Python 3.12.16 (`RUN-CP5-20261122-212810`), defeitos descritos exclusivamente por sintoma, comparação T6 humano vs. IA (`H-01..H-12` vs. `AI-01..AI-12`), reconstrução da cobertura e desenho inicial dos casos de lacuna (`F-31..F-47`).
- **CP06 (Near-final Review & Demonstration):** Separação formal da suite humana original congelada (`Trabalho_CP6/baseline_humana/`), adição e validação nominal dos 19 casos de lacuna (`F-31..F-49`), execução oficial em Python 3.12.16 (`RUN-CP6-20261205-183401`), repetição dos 9 controlos de processo (`P-BR05-01..04` e `P-ROB-01..05`) em Python 3.12.16, workbook oficial no template do docente (`TestResults_T08_CP06_template.xlsx`), rascunho do relatório final de 4–6 páginas (`Relatorio_Final_rascunho.md`) e guião de demonstração (`DEMO.md`).

---

## 2. Estrutura do Repositório

```text
TVSI_2627/
├── README.md                                  # Documentação principal e guia de reprodução (atualizado até CP06)
├── MANIFEST_ENTREGA.md                        # Manifesto histórico do CP04 (preservado)
├── historico/                                 # Relatórios de auditoria e consolidados CP04/CP05 (fora do ZIP de entrega)
├── CLAUDE.md                                  # Guia de contexto e convenções do projeto
├── .gitignore                                 # Regras de exclusão Git (macOS, Python)
├── TVSI_T08_Grupo5_CP03.zip                   # Arquivo histórico de submissão CP03
├── TVSI_T08_Grupo5_CP04.zip (.sha256)         # Arquivo histórico de submissão CP04
├── TVSI_T08_Grupo5_CP05.zip (.sha256)         # Arquivo histórico de submissão CP05
├── TVSI_T08_Students_B1.0/                    # Pacote baseline oficial fornecido pelo docente
│   ├── BusinessRules.md / .html               # Regras de negócio normativas (BR-01 a BR-08)
│   ├── StudentAssignment.md / .html           # Guião e requisitos de avaliação do trabalho
│   ├── START_HERE.md / .html                  # Instruções de arranque inicial
│   ├── AI_PROVENANCE.md / .html               # Registo de proveniência da IA e cronologia de congelamento
│   ├── TestResults_T08_Template.xlsx          # Livro Excel oficial (6 folhas, coluna Requirement IDs, OpenXML validado)
│   └── app/                                   # Ambiente de execução da aplicação
│       ├── shipping.py                        # Objeto de teste (função quote) - baseline intocada
│       ├── run_cases.py                       # Runner oficial de testes JSON
│       ├── human_cases.json                   # Caso técnico de verificação de ambiente (H-ENV)
│       ├── human_cases.results.json           # Resultado da verificação técnica de ambiente
│       └── ai_candidates.json                 # 12 candidatos de teste IA fornecidos
├── Trabalho_CP1/                              # Checkpoint 1 — Charter e Ambiente
│   ├── CP1.md                                 # Relatório do CP01 (charter, papéis, riscos, revisão estática)
│   └── TestResults_T08_Template.xlsx          # Cópia sincronizada do workbook oficial
├── Trabalho_CP2/                              # Checkpoint 2 — Revisão Estática, Modelo e Oráculo
│   ├── CP2.md                                 # Especificação técnica e modelo de oráculo independente
│   ├── Relatorio_CP2.md                       # Relatório do CP02 e resultados da suite humana congelada
│   ├── human_cases.json                       # Suite humana congelada (16 casos: H-01 a H-16)
│   └── human_cases.results.json               # Evidência de execução da suite humana (10 PASS / 6 FAIL)
├── Trabalho_CP3/                              # Checkpoint 3 — Revisão IA, Suite Final e Validação
│   ├── CP3.md                                 # Planeamento da revisão dos candidatos IA
│   ├── Relatorio_CP3.md                       # Relatório consolidado e auditado do CP03
│   ├── final_cases.json                       # Suite combinada de 21 casos do CP03
│   ├── final_cases.results.json               # Evidência CP03 em Python 3.9.6 (13 PASS / 8 FAIL)
│   ├── final_cases.results.py312.json         # Evidência CP03 em Python 3.12.7 (13 PASS / 8 FAIL)
│   ├── verify_br05_independence.py            # Procedimento de teste computacional de BR-05
│   ├── br05_independence.results.json         # Evidência BR-05 em Python 3.9.6 (PASS)
│   ├── br05_independence.py312.json          # Evidência BR-05 em Python 3.12.7 (PASS)
│   └── audit_project.py                       # Script preliminar de auditoria do CP03
└── Trabalho_CP4/                              # Checkpoint 4 — Execuções, Evidências e Fecho
    ├── CP4.md                                 # Plano de Execução de Testes e Gestão de Evidências
    ├── Relatorio_CP4.md                       # Relatório Técnico Integral do CP04
    ├── human_cases_cp4.json                   # Suite humana integral (17 casos: H-ENV + H-01..H-16)
    ├── final_cases.json                       # Suite final combinada oficial de 30 casos (H-01..16 + F-17..30)
    ├── audit_cp4.py                           # Automação de auditoria formal das 11 áreas normativas
    ├── update_workbook_cp4.py                 # Script gerador do livro de cálculo oficial OpenXML
    ├── TestResults_T08_Template.xlsx          # Cópia de trabalho do workbook oficial atualizado
    ├── runs/                                  # Registos brutos de execução oficial em formato JSON
    │   ├── human_17_execution.json            # Execução da suite humana de 17 casos (11 PASS / 6 FAIL)
    │   ├── ai_candidates_execution.json       # Execução original dos 12 candidatos IA (10 PASS / 2 FAIL)
    │   ├── final_cases_execution.json         # Execução da suite final de 30 casos em Py 3.9 (20 PASS / 10 FAIL)
    │   └── final_cases_execution.py312.json   # Execução da suite final de 30 casos em Py 3.12 (20 PASS / 10 FAIL)
    └── evidence/                              # Evidências especializadas de controlo e robustez
        ├── br05_independence_cp4.json         # Evidência computacional das 4 propriedades BR-05 (PASS)
        └── runner_robustness_evidence.json    # Evidência dos 5 cenários de robustez do runner (Exit Code 2)
├── Trabalho_CP5/                              # Checkpoint 5 — Cobertura, Reexecução 3.12 e Restauro Baseline
│   ├── CP5.md / Relatorio_CP5.md              # Plano e relatório entregue no CP05
│   ├── AI_DISCLOSURE.md                       # Declaração de IA do CP05
│   ├── TestResults_T08_CP05.xlsx              # Workbook CP05 (cópia entregue preservada em entregue/)
│   ├── tools/oracle.py                        # Oráculo independente derivado das BR
│   ├── evidence/baseline_restauro_20261122/   # Evidência da reposição integral da baseline do docente
│   └── runs/RUN-CP5-20261122-212810/          # Execução conforme Python 3.12.16, t6_comparacao e reproduções isoladas
└── Trabalho_CP6/                              # Checkpoint 6 — Consolidação Quase-Final e Demonstração
    ├── Relatorio_Final_rascunho.md            # Rascunho do relatório final (4–6 páginas; 1872 palavras no corpo)
    ├── Relatorio_CP6.md                       # Correções ao Word cumulativo e capítulo CP06
    ├── AI_DISCLOSURE.md                       # Declaração consolidada de IA e contribuições (CP01–CP06)
    ├── CP6_pendentes.md                       # Lista atualizada de pendências até 15/12/2026
    ├── DEMO.md                                # Guião da demonstração de 9/12/2026
    ├── MANIFEST_ENTREGA_CP06.md               # Manifesto pré-entrega CP06 (distinto do histórico CP04 e do futuro manifesto do ZIP)
    ├── CONFIRMACAO_CONTRIBUICOES_CP06.md      # Formulário pendente de confirmação escrita individual dos 4 membros
    ├── INSTRUCOES_REPRODUCAO_CRUZADA.md       # Instruções de reprodução cruzada (RUN-CP6X) para Érica Moreira
    ├── TestResults_T08_CP06_template.xlsx     # Workbook oficial (template do docente alargado, valores cacheados e fullCalcOnLoad)
    ├── TestResults_T08_CP06.xlsx              # Workbook detalhado de apoio (11 colunas em Executions)
    ├── baseline_humana/                       # Cópia de referência da suite humana original congelada (H-01..H-16)
    ├── gap_cases_cp6.json / .design.json      # Desenho congelado dos 19 casos de lacuna (F-31..F-49)
    ├── validacao_gap_cases.md                 # Validação nominal das expectativas F-31..F-49 (Rui Carneiro, 05-12-2026)
    ├── csv_import/layout_professor/           # CSVs normalizados para o template do docente
    ├── runs/RUN-CP6-20261205-183401/          # Execução oficial CP06 em Python 3.12.16 (final, gap cases, P-BR05, P-ROB)
    ├── evidence/                              # Evidências de consistência, cobertura, hashes e relatórios de auditoria CP06
    └── tools/                                 # Scripts de verificação, demonstração e construção do workbook CP06
```

---

## 3. Síntese dos Resultados Oficiais de Execução (Python 3.12.16)

| Suite de Testes | Run Oficial | Casos | PASS | FAIL | Observações |
|---|---|:---:|:---:|:---:|---|
| **Humana original — camada (a) (`H-01..H-16`)** | `RUN-CP5-20261122-212810` | **16** | **10** | **6** | Congelada no commit `54ec4d3`; exclui `H-ENV` |
| **Humana + `H-ENV`** | `RUN-CP5-20261122-212810` | **17** | **11** | **6** | Inclui smoke test de ambiente `H-ENV` (PASS) |
| **Candidatos IA originais (`AI-01..AI-12`)** | `RUN-CP5-20261122-212810` | **12** | **10** *(runner)* | **2** | `AI-05` e `AI-06` passam com expectativas erradas (`DATA-01`, `DATA-02`) |
| **Suite Final — camadas (a)+(b) (`H-01..H-16`, `F-17..F-30`)** | `RUN-CP6-20261205-183401` | **30** | **20** | **10** | Sem divergências face ao `RUN-CP5` |
| **Casos de Lacuna — camada (c) (`F-31..F-49`)** | `RUN-CP6-20261205-183401` | **19** | **10** | **9** | Nenhum defeito novo (`DEF-01`, `DEF-03`, `DEF-04` apenas) |
| **Controlos de Processo (`P-BR05-01..04`, `P-ROB-01..05`)** | `RUN-CP6-20261205-183401` | **9** | **9** | **0** | Repetidos em Python 3.12.16 com paridade face ao CP04 |
| **Execução Individual Rui (`final_cases` + `gap_cases_cp6`)** | `RUN-CP6-RUI-20261209-095500` | **49** | **30** | **19** | Executado por Rui Carneiro (09-12-2026, macOS 26.7.3, Py 3.9.6 — abaixo de BR-06 3.10+); **0 divergências** face a `RUN-CP6` |

> **Nota Metodológica Crucial:** Os casos `AI-05` e `AI-06` obtêm `PASS` no runner original porque as expectativas fornecidas pela IA reproduzem os próprios defeitos do código. A avaliação humana independente das regras de negócio demonstrou que estes casos contêm expectativas inválidas (`DATA-01` e `DATA-02`), tendo sido rejeitados na revisão. O runner histórico foi preservado sem adulteração artificial.

---

## 4. Instruções de Reprodução e Execução

### Requisitos
- **Python:** Versão 3.10 ou superior (ou Python 3.9.6 do macOS, com paridade demonstrada).
- **Sem dependências externas:** O projeto utiliza estritamente módulos padrão do Python.

### Execução da Suite Final do CP04 (30 casos)
```bash
PYTHONPATH=TVSI_T08_Students_B1.0/app python3 TVSI_T08_Students_B1.0/app/run_cases.py Trabalho_CP4/final_cases.json
```
*Gera `Trabalho_CP4/final_cases.results.json` com 20 PASS e 10 FAIL (exit code 1).*

### Execução da Suite Humana do CP04 (17 casos)
```bash
PYTHONPATH=TVSI_T08_Students_B1.0/app python3 TVSI_T08_Students_B1.0/app/run_cases.py Trabalho_CP4/human_cases_cp4.json
```
*Gera `Trabalho_CP4/human_cases_cp4.results.json` com 11 PASS e 6 FAIL (exit code 1).*

### Execução dos Candidatos Originais de IA (12 casos)
```bash
PYTHONPATH=TVSI_T08_Students_B1.0/app python3 TVSI_T08_Students_B1.0/app/run_cases.py TVSI_T08_Students_B1.0/app/ai_candidates.json
```
*Gera 10 PASS e 2 FAIL (exit code 1).*

### Validação da Regra de Independência BR-05 (4 Propriedades)
```bash
python3 Trabalho_CP3/verify_br05_independence.py
```
*Demonstra determinismo, ausência de estado residual, imutabilidade e isolamento de ficheiros (veredicto PASS).*

### Execução da Auditoria Automatizada Completa do CP04
```bash
python3 Trabalho_CP4/audit_cp4.py
```
*Audita as 11 áreas normativas, baseline, integridade do Excel, correspondência de requisitos e conformidade do ZIP.*

---

## 5. Defeitos observados (descrição só por sintoma)

A baseline `shipping.py` ficou intacta. Os defeitos descrevem-se apenas por input, resultado esperado pelas BR e resultado observado, sem hipóteses de causa no código:

| ID | Regra | Input | Esperado (BR) | Observado | Casos que falham na suite final |
|---|:---:|---|---|---|---|
| **DEF-01** | BR-01, BR-02 | 20000, LOCAL, false | OK / 12 | INVALID / null | `H-07` |
| **DEF-02** | BR-02 | 1000, LOCAL, false | OK / 5 | OK / 8 | `H-03` |
| **DEF-03** | BR-02, BR-03 | 500, REMOTE, false | OK / 9 | OK / 4 | `H-10, H-12, H-13, F-18, F-29` |
| **DEF-04** | BR-04, BR-05 | 5001, REMOTE, true | UNAVAILABLE / null | OK / 10 | `H-14, F-19, F-30` |

*Total de falhas na suite final: 1 (DEF-01) + 1 (DEF-02) + 5 (DEF-03) + 3 (DEF-04) = 10 casos FAIL.* Os casos de lacuna do CP06 estão em `Trabalho_CP6/runs/RUN-CP6-20261205-183401/RUN_SUMMARY.md`.

---

## 6. Utilização de Inteligência Artificial e Declaração de Autoria

- **Fixture Inicial de IA (`ai_candidates.json`):** Gerado por Codex (GPT-6) no âmbito pedagógico da UC.
- **Ferramenta de Assistência do Grupo:** Claude Sonnet 4.6 (Anthropic Claude Code) utilizado como acelerador de desenvolvimento e testes.
- **Supervisão e Decisão Humana:** 100% das asserções, inputs, resultados esperados e classificações de defeitos foram verificados manualmente pela equipa com base estrita nas regras BR-01 a BR-08.

---

## CP06 — Relatório quase final e demonstração (9/12/2026)

- Rascunho do relatório final (1872 palavras no corpo): `Trabalho_CP6/Relatorio_Final_rascunho.md`
- Suite humana original congelada (`H-01..H-16`, commit `54ec4d3`): `Trabalho_CP6/baseline_humana/`
- Workbook oficial (template do docente alargado, valores cacheados gravados e `fullCalcOnLoad="1"`; validação visual no Excel pendente): `Trabalho_CP6/TestResults_T08_CP06_template.xlsx`
- Workbook detalhado de apoio (11 colunas em Executions): `Trabalho_CP6/TestResults_T08_CP06.xlsx`
- Execuções CP06: `Trabalho_CP6/runs/RUN-CP6-20261205-183401/` (Eduardo Dias, Py 3.12.16) e `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/` (Rui Carneiro, 49 casos em Py 3.9.6, 0 divergências)
- Verificação automática de consistência: `python3 Trabalho_CP6/tools/verificacao_consistencia.py` → `Trabalho_CP6/evidence/verificacao_consistencia.txt`
- Declaração de IA (CP01–CP06): `Trabalho_CP6/AI_DISCLOSURE.md` (confirmação individual em `Trabalho_CP6/CONFIRMACAO_CONTRIBUICOES_CP06.md`)
- Guião da demonstração: `Trabalho_CP6/DEMO.md` (script `Trabalho_CP6/tools/demo.sh`) e instruções de reprodução cruzada: `Trabalho_CP6/INSTRUCOES_REPRODUCAO_CRUZADA.md`
- Manifestos: `MANIFEST_ENTREGA.md` (histórico CP04, preservado); `Trabalho_CP6/MANIFEST_ENTREGA_CP06.md` (manifesto pré-entrega CP06; o manifesto definitivo do ZIP só será emitido após geração e validação do arquivo final)
- Correções pendentes até 15/12: `Trabalho_CP6/CP6_pendentes.md`
