# Validação humana dos gap cases F-31..F-49 — CP06 · Grupo 5

Suite: `Trabalho_CP6/gap_cases_cp6.json` (desenho em `gap_cases_cp6.design.json`).
As expectativas vêm só do texto de BR-01..BR-05 (`TVSI_T08_Students_B1.0/BusinessRules.md`).
Não foram obtidas a partir do `shipping.py` nem de qualquer execução.
Verificação automática: `Trabalho_CP5/tools/oracle.py` deu 0 divergências em 19 casos (`evidence/oraculo_gap_cases_cp6.txt`).
Essa verificação **não substitui** a validação humana. As colunas "Validado por" e "Data" só podem ser preenchidas por um membro do grupo depois de rever cada derivação.

| ID | Input (weight, zone, express) | Esperado | BR | Derivação a partir do texto da BR | Validado por | Data |
|---|---|---|---|---|---|---|
| F-31 | null, "LOCAL", false | INVALID / null | BR-01 | O peso tem de ser "an actual integer in grams". `null` não é inteiro, por isso a entrada é inválida e devolve INVALID com fee null. | Rui | 05-12-2026 |
| F-32 | "500", "LOCAL", false | INVALID / null | BR-01 | O valor "500" é uma string e não um inteiro. A BR diz "no trimming/coercion", logo não pode ser convertido. Resultado: INVALID / null. | Rui | 05-12-2026 |
| F-33 | 500, null, false | INVALID / null | BR-01 | A zona tem de ser "exactly LOCAL or REMOTE". `null` não é nenhum dos dois, logo INVALID / null. | Rui | 05-12-2026 |
| F-34 | 500, "", false | INVALID / null | BR-01 | A string vazia não é exatamente LOCAL nem REMOTE, logo INVALID / null. | Rui | 05-12-2026 |
| F-35 | 500, "LOCAL", null | INVALID / null | BR-01 | O express tem de ser "an actual boolean". `null` não é booleano, logo INVALID / null. | Rui | 05-12-2026 |
| F-36 | 1000, "REMOTE", false | OK / 9 | BR-02, BR-03 | 1000 está em 1–1000 inclusive, base 5 €. REMOTE soma +4 €. Sem express. 5 + 4 = **9 €**. | Rui | 05-12-2026 |
| F-37 | 1001, "REMOTE", false | OK / 12 | BR-02, BR-03 | 1001 está em 1001–5000, base 8 €. REMOTE soma +4 €. 8 + 4 = **12 €**. | Rui | 05-12-2026 |
| F-38 | 5000, "REMOTE", false | OK / 12 | BR-02, BR-03 | 5000 está em 1001–5000 inclusive, base 8 €. REMOTE soma +4 €. 8 + 4 = **12 €**. | Rui | 05-12-2026 |
| F-39 | 5001, "REMOTE", false | OK / 16 | BR-02, BR-03 | 5001 está em 5001–20000, base 12 €. REMOTE soma +4 €. Sem express, por isso a BR-04 não se aplica. 12 + 4 = **16 €**. | Rui | 05-12-2026 |
| F-40 | 20000, "REMOTE", false | OK / 16 | BR-01, BR-02, BR-03 | 20000 é o máximo válido (inclusive), base 12 €. REMOTE soma +4 €. 12 + 4 = **16 €**. | Rui | 05-12-2026 |
| F-41 | 1000, "REMOTE", true | OK / 15 | BR-02, BR-03, BR-04 | 1000 ≤ 5000, por isso o express REMOTE está disponível (BR-04). Base 5 € + REMOTE 4 € + express 6 € = **15 €**. | Rui | 05-12-2026 |
| F-42 | 1001, "REMOTE", true | OK / 18 | BR-02, BR-03, BR-04 | 1001 ≤ 5000, logo disponível. Base 8 € + 4 € + 6 € = **18 €**. | Rui | 05-12-2026 |
| F-43 | 20000, "REMOTE", true | UNAVAILABLE / null | BR-01, BR-04, BR-05 | 20000 é um peso válido (BR-01). REMOTE com express acima de 5000 g fica indisponível (BR-04). A disponibilidade tem precedência sobre o cálculo da fee e não há fee parcial (BR-05). Resultado: UNAVAILABLE / null. | Rui | 05-12-2026 |
| F-44 | 0, "REMOTE", true | INVALID / null | BR-01, BR-05 | 0 está fora de 1–20000, logo INVALID. A validação tem precedência sobre a disponibilidade (BR-05), por isso não se avalia a BR-04. Resultado: INVALID / null. | Rui | 05-12-2026 |
| F-45 | 19999, "LOCAL", false | OK / 12 | BR-01, BR-02 | 19999 está em 5001–20000, base 12 €. LOCAL não soma nada e não há express. Total: **12 €**. | Rui | 05-12-2026 |
| F-46 | 10000, "REMOTE", true | UNAVAILABLE / null | BR-04 | Peso válido, REMOTE, express, e 10000 > 5000. Resultado: UNAVAILABLE / null. | Rui | 05-12-2026 |
| F-47 | 10001, "REMOTE", true | UNAVAILABLE / null | BR-04 | Peso válido, REMOTE, express, e 10001 > 5000. Resultado: UNAVAILABLE / null. | Rui | 05-12-2026 |
| **F-48** (novo) | 12500, "REMOTE", true | UNAVAILABLE / null | BR-04 | Peso válido (1–20000), REMOTE, express, e 12500 > 5000. A BR-04 não faz distinção dentro de 5001–20000. Resultado: UNAVAILABLE / null. | Rui | 05-12-2026 |
| **F-49** (novo) | 15000, "REMOTE", true | UNAVAILABLE / null | BR-04 | Peso válido, REMOTE, express, e 15000 > 5000. Resultado: UNAVAILABLE / null. | Rui | 05-12-2026 |

## Notas

- Os casos F-48 e F-49 são pontos interiores neutros da partição "REMOTE + express + peso > 5000". Foram recomendados no CP05 para delimitar o sintoma de DEF-04 sem depender de valores "redondos" como 10000 ou 20000. Foram escolhidos antes de qualquer execução em CP06.
- Os casos F-46 e F-47 ficam inalterados. A limitação de os pontos de caracterização terem sido escolhidos depois de observar DEF-04 já está declarada no CP05.
- Se alguma expectativa for contestada, corrige-se o desenho, faz-se um novo commit e esse caso só é executado depois de nova confirmação.

## Registo da validação

- Validação humana em bloco dos 19 casos (F-31..F-49) feita por **Rui** em **05-12-2026**, sem expectativas contestadas. A confirmação foi transmitida por Eduardo Dias na sessão de Claude Code.
