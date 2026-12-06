# Importar os dados do CP06 no Excel do professor

## Estado

A importação já foi feita: o workbook oficial é `Trabalho_CP6/TestResults_T08_CP06_template.xlsx` (template alargado preenchido com estes CSV por `tools/preencher_template_cp6.py`). Em **06-12-2026** (commit `78709cb`), os valores cacheados das fórmulas da folha `Coverage` foram gravados no ficheiro com `calcPr fullCalcOnLoad="1"` (para recálculo automático ao abrir no Microsoft Excel). A mensagem do commit `78709cb` atribui o cálculo dos valores ao LibreOffice, mas a inspeção do XML mostra `docProps/app.xml` = `Openpyxl 3.1.5` e **não existe log nem versão do LibreOffice arquivados no repositório**. Na auditoria confirmou-se a paridade integral dos 6 CSV com o workbook (0 divergências) e dos valores cacheados R01–R08 (`24/24, 25/25, 17/17, 12/12, 7/7, 5/5, 5/5, 0/0`). **O Microsoft Excel ainda não foi utilizado** — permanece pendente a abertura e validação visual no Microsoft Excel (`CP6_pendentes.md` #3). Os passos abaixo ficam como registo de como foi feito e para repetir se for preciso.

## Como foi feito

1. Abrir `Trabalho_CP6/TestResults_T08_Template_alargado.xlsx`. É uma cópia do template do professor com tabelas, validações, formatação e fórmulas alargadas da linha 84/120 até à 300. O conteúdo do professor fica intacto.
2. Importar os CSV de `layout_professor/` (separador `;`, UTF-8 com BOM), colando a partir da **linha 5** de cada folha:

   | Ficheiro | Folha | Linhas |
   | --- | --- | ---: |
   | `Test_Cases.csv` | Test Cases | 59 |
   | `Executions.csv` | Executions | 185 |
   | `Defects.csv` | Defects | 10 |
   | `Static_Review.csv` | Static Review | 5 |
   | `Technique.csv` | Technique | 25 |
   | `Coverage_ligacoes_A21.csv` | Coverage, **só colunas A–B a partir da linha 21** (C–E são fórmulas) | 95 |

   A primeira linha de cada CSV é o cabeçalho do template. Não a coles, porque já existe na linha 4.
3. Carregar em Fórmulas > Calcular agora. A tabela R01–R08 tem de dar: R01 24/24, R02 25/25, R03 17/17, R04 12/12, R05 7/7, R06 5/5, R07 5/5, R08 0/0, tal como em `evidence/coverage_valores_esperados.txt`.

O script `tools/alargar_template_cp6.py` já fez esta importação numa cópia temporária e simulou as fórmulas. O resultado coincide com os valores esperados.

**Nunca editar `TVSI_T08_Students_B1.0/TestResults_T08_Template.xlsx`.** O script só o lê. O SHA-256 foi verificado igual antes e depois.

## Diferenças de layout tratadas nos CSV

- **Executions:** o template do professor tem 9 colunas (Run ID, Test ID, Date / environment, Actual outputs, Actual side effects, Tester / notes, Verdict, Evidence, Defect IDs). O nosso workbook tem 11. Nos CSV, "Requirement ID(s)" e "Expected outputs" foram para a coluna "Tester / notes" (`<tester> | Req: … | Expected: …`). Test ID e Verdict continuam nas colunas B e G, que são as que as fórmulas de Coverage leem.
- **Prioridade (`Test Cases`) vs. Severidade (`Defects`):** a lista de validação da coluna `Priority` na folha `Test Cases` do template só aceita `High/Medium/Low`; por isso, em `Test Cases`, converteu-se Alta → High, Média → Medium e **Crítica → High** (`H-13` e `H-14`). Na folha `Defects`, a coluna `Severity / rationale` é texto livre e **preserva integralmente a severidade original de todos os defeitos**, incluindo `DEF-03` como **Crítica**.

## Outros ficheiros

- `Trabalho_CP6/TestResults_T08_CP06.xlsx` é a versão detalhada de apoio (11 colunas em Executions, gerada por `tools/build_workbook_cp6.py`). É a origem destes CSV.
