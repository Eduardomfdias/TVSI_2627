# Ferramentas CP06 — origem e diferenças

Nenhum script original do CP03, CP04 ou CP05 foi alterado. As versões CP06 são cópias ou scripts novos.

| Ficheiro CP06 | Origem | Diferença |
|---|---|---|
| `verify_br05_independence_cp6.py` | `Trabalho_CP3/verify_br05_independence.py` (usado no CP04 → `br05_independence_cp4.json`) | Muda só uma linha (`verify_br05_independence_cp6.diff`). O `app_dir` passa a vir de `argv[2]`, que é a cópia do run, e deixa de ser a baseline `TVSI_T08_Students_B1.0/app`. Assim o controlo BR-05-EXT-04 observa a cópia, e a baseline nunca é importada nem usada para escrever. Os testes e as expectativas ficaram inalterados. |
| `runner_robustness_cp6.py` | Novo. No CP04 os 5 cenários (`Trabalho_CP4/evidence/runner_robustness_evidence.json`) foram executados sem script arquivado | Reproduz os mesmos 5 cenários (P-ROB-01..05) com `run_cases.py` da cópia do run, como subprocesso, a partir de uma pasta temporária, e regista exit code, stdout e ficheiros criados em `app/`. |
| `build_workbook_cp6.py` | `Trabalho_CP5/tools/build_workbook.py` | Parte do workbook CP05 e acrescenta F-48/F-49, as execuções RUN-CP6, linhas P-BR05/P-ROB, o suporte novo em Defects e as ligações de Coverage. Ver o cabeçalho do script. |
| `alargar_template_cp6.py` | Novo | Lê o template do docente (só leitura) e grava `TestResults_T08_Template_alargado.xlsx` com tabelas, validações e fórmulas até à linha 300. Gera também `csv_import/layout_professor/*.csv` no layout do docente e testa a importação simulando as fórmulas de Coverage. |
| `preencher_template_cp6.py` | Novo | Preenche o template alargado com os CSV de `csv_import/layout_professor/` e grava `TestResults_T08_CP06_template.xlsx` (workbook principal). Confirma que a estrutura e as fórmulas não mudaram e simula a Coverage. |
| `verificacao_consistencia.py` | Novo | Confere relatório, `.results.json`, os dois workbooks e a cobertura; escreve `evidence/verificacao_consistencia.txt`. |
| `demo.sh` | Novo | Cria uma cópia limpa de `app/` numa pasta temporária e corre os casos da demonstração um a um. |

`Trabalho_CP4/test_auditor_robustness.py` **não** foi reexecutado. É um meta-teste do auditor de empacotamento do CP04 (`audit_cp4.py`, manifesto e ZIP do CP04) e não testa o runner nem o `quote()`. Não faz parte de P-BR05 nem de P-ROB.

Oráculo: continua a usar-se `Trabalho_CP5/tools/oracle.py`, sem alterações. Deriva o esperado apenas de BR-01..BR-05 e não importa `shipping.py`.

Interpretadores: os testes (runner e controlos) correram em `/opt/homebrew/bin/python3.12` (3.12.16). A geração do workbook corre em `/usr/bin/python3` (3.9.6), porque o openpyxl só está instalado nesse interpretador. É ferramenta de documentação e não executa o objeto de teste.
