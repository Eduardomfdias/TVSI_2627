# Instruções de Reprodução Cruzada e Preparação Individual da Demonstração — CP06
## Projeto TVSI 2026/27 — T08 — Grupo 5

- **Estado da reprodução cruzada:** **PENDENTE DE EXECUÇÃO** (`CP6_pendentes.md` #2)
- **Responsável pela reprodução cruzada:** Érica Moreira (`pg65641`) · **Prazo:** 12 de dezembro de 2026
- **Objetivo:** Executar independentemente as suites oficiais numa **segunda máquina** (distinta da máquina de Eduardo Dias onde correu `RUN-CP6-20261205-183401`), produzindo um registo de execução novo e auditável (`RUN-CP6X-<YYYYMMDD>-<HHMMSS>`), sem alterar a baseline nem sobrescrever execuções anteriores.

---

## 1. Requisitos Prévios (Segunda Máquina)

1. Python **3.10 ou superior** (exigido por BR-06; verificar com `python3 --version`).
2. Repositório sincronizado com `origin/main` (registar `git rev-parse HEAD`).
3. **Nunca** executar ou escrever dentro de `TVSI_T08_Students_B1.0/app/`: trabalhar sempre numa cópia limpa dentro da nova pasta de run.

---

## 2. Procedimento Passo a Passo (`RUN-CP6X`)

```bash
# 1. Definir Run ID único (substituir timestamp UTC se necessário)
RUN_ID="RUN-CP6X-$(date -u +%Y%m%d-%H%M%S)"
RUN_DIR="Trabalho_CP6/runs/${RUN_ID}"
mkdir -p "${RUN_DIR}/app" "${RUN_DIR}/results" "${RUN_DIR}/suites"
echo "${RUN_ID}" > "${RUN_DIR}/RUN_ID"

# 2. Registar ambiente e commit
{
  echo "Run ID: ${RUN_ID}"
  echo "Date UTC: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "Tester: Érica Moreira"
  echo "OS: $(uname -a)"
  echo "Python: $(python3 --version)"
  echo "Git HEAD: $(git rev-parse HEAD)"
} > "${RUN_DIR}/ENVIRONMENT.txt"

# 3. Copiar baseline limpa e registar SHA-256 ANTES
cp TVSI_T08_Students_B1.0/app/shipping.py TVSI_T08_Students_B1.0/app/run_cases.py "${RUN_DIR}/app/"
cp Trabalho_CP4/final_cases.json "${RUN_DIR}/suites/final_cases.json"
cp Trabalho_CP6/gap_cases_cp6.json "${RUN_DIR}/suites/gap_cases_cp6.json"
shasum -a 256 TVSI_T08_Students_B1.0/app/shipping.py TVSI_T08_Students_B1.0/app/run_cases.py \
  "${RUN_DIR}/app/shipping.py" "${RUN_DIR}/app/run_cases.py" > "${RUN_DIR}/sha256_before.txt"

# 4. Executar final_cases (30 casos) na cópia limpa
cp "${RUN_DIR}/suites/final_cases.json" "${RUN_DIR}/app/"
(cd "${RUN_DIR}/app" && python3 -E -s run_cases.py final_cases.json > "../results/final_cases.stdout.txt")
EC_FINAL=$?
mv "${RUN_DIR}/app/final_cases.results.json" "${RUN_DIR}/results/final_cases.${RUN_ID}.results.json"
rm "${RUN_DIR}/app/final_cases.json"

# 5. Executar gap_cases_cp6 (19 casos) na cópia limpa
cp "${RUN_DIR}/suites/gap_cases_cp6.json" "${RUN_DIR}/app/"
(cd "${RUN_DIR}/app" && python3 -E -s run_cases.py gap_cases_cp6.json > "../results/gap_cases_cp6.stdout.txt")
EC_GAP=$?
mv "${RUN_DIR}/app/gap_cases_cp6.results.json" "${RUN_DIR}/results/gap_cases_cp6.${RUN_ID}.results.json"
rm "${RUN_DIR}/app/gap_cases_cp6.json"

# 6. Registar exit codes e SHA-256 DEPOIS
printf "final_cases=%s\ngap_cases_cp6=%s\n" "${EC_FINAL}" "${EC_GAP}" > "${RUN_DIR}/exit_codes.txt"
shasum -a 256 TVSI_T08_Students_B1.0/app/shipping.py TVSI_T08_Students_B1.0/app/run_cases.py \
  "${RUN_DIR}/app/shipping.py" "${RUN_DIR}/app/run_cases.py" > "${RUN_DIR}/sha256_after.txt"
```

---

## 3. Critérios de Validação da Reprodução Cruzada

- `sha256_before.txt` e `sha256_after.txt` devem ser idênticos e coincidir com:
  - `shipping.py`: `693d5db56573f0458c99d8ab00073cb99400133c40d3f3eb5294033aa8029077`
  - `run_cases.py`: `36e1f23173dbf7c4e187910e65e1e02c7bcdea963c8f1b4b68425f60eb36c293`
- Comparar `final_cases.${RUN_ID}.results.json` e `gap_cases_cp6.${RUN_ID}.results.json` caso a caso com `RUN-CP6-20261205-183401` (esperado: `20 PASS / 10 FAIL`, exit code `1` em `final_cases`; `10 PASS / 9 FAIL`, exit code `1` em `gap_cases_cp6`; qualquer diferença deve ser registada e explicada, nunca ocultada).
- Registar um `RUN_SUMMARY.md` curto dentro de `${RUN_DIR}/` e atualizar `CP6_pendentes.md` #2.

---

## 4. Preparação Individual da Demonstração (4 Elementos)

O ensaio documentado em `Trabalho_CP6/evidence/demo_ensaio_20261205.txt` confirma apenas o funcionamento técnico do script `tools/demo.sh` numa máquina; **não comprova, por si só, que cada elemento consegue explicar e reproduzir autonomamente os seus casos**.

Antes da apresentação de 15 minutos (`CP6_pendentes.md` #4), cada elemento deve ensaiar individualmente a reprodução e explicação exclusivamente a partir das regras de negócio (BR-01 a BR-08):

| Membro | Caso(s) atribuídos (`DEMO.md`) | Evidência de preparação individual |
|---|---|---|
| **Eduardo Dias** | `H-07` (`DEF-01`) | `[ ]` Ensaiado autonomamente |
| **Rui Carneiro** | `H-03` (`DEF-02`) | `[ ]` Ensaiado autonomamente |
| **Beatriz Barbosa** | `H-10` (`DEF-03`) | `[ ]` Ensaiado autonomamente |
| **Érica Moreira** | `H-14` (`DEF-04`) e `AI-09` (`DATA-03`) | `[ ]` Ensaiado autonomamente |
