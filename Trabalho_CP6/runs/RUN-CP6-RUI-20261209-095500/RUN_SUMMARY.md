# RUN-CP6-RUI-20261209-095500 — Execução Individual CP06 (Rui Carneiro)

- **Run ID:** `RUN-CP6-RUI-20261209-095500`
- **Data (UTC):** `2026-12-09T09:53:54Z`
- **Tester:** **Rui Carneiro** (`pg63791`)
- **Build:** `T08-B1.0`
- **SO:** macOS 26.7.3 (`25G342`), `arm64` (`MacBook-Air-de-Admin.local`)
- **Python:** `Python 3.9.6` (`/usr/bin/python3`)
- **Comando:** `/usr/bin/python3 -E -s run_cases.py <suite>.json` (executado em cópia limpa `app/`)
- **Commit base:** `de99f236ce255745fe291339c47e13ed88e0c53f`

> [!NOTE]
> **Nota de conformidade BR-06:** O único interpretador Python instalado na máquina de Rui Carneiro é `Python 3.9.6`, abaixo do requisito declarado em BR-06 (`Python 3.10+`). Esta execução regista a participação individual real de Rui Carneiro nos testes do CP06 e demonstra **paridade integral (0 divergências em 49 casos)** face ao run oficial conforme `RUN-CP6-20261205-183401` (Python 3.12.16), que permanece como execução oficial de referência em ambiente conforme. Os 9 controlos de processo (`P-BR05-01..04` e `P-ROB-01..05`) não foram repetidos neste run por já terem sido executados em Python 3.12.16 no `RUN-CP6-20261205-183401` e por esta máquina não dispor de Python 3.10+.

---

## Isolamento e Integridade
- `shipping.py` e `run_cases.py` foram copiados de `TVSI_T08_Students_B1.0/app/` para `app/`. Nenhum ficheiro foi escrito na pasta original do docente.
- SHA-256 idênticos antes e depois (`sha256_before.txt` == `sha256_after.txt`):
  - `shipping.py`: `693d5db56573f0458c99d8ab00073cb99400133c40d3f3eb5294033aa8029077`
  - `run_cases.py`: `36e1f23173dbf7c4e187910e65e1e02c7bcdea963c8f1b4b68425f60eb36c293`

---

## Resultados por Suite

| Suite | Casos | PASS | FAIL | BLOCKED | Exit code | Ficheiro de Evidência |
|---|---:|---:|---:|---:|---:|---|
| `final_cases.json` (`H-01..H-16` + `F-17..F-30`) | 30 | 20 | 10 | 0 | 1 | `results/final_cases.RUN-CP6-RUI-20261209-095500.results.json` |
| `gap_cases_cp6.json` (`F-31..F-49`) | 19 | 10 | 9 | 0 | 1 | `results/gap_cases_cp6.RUN-CP6-RUI-20261209-095500.results.json` |
| **Total (Rui Carneiro)** | **49** | **30** | **19** | **0** | — | — |

- **FAIL em `final_cases` (10):** `H-03` (`DEF-02`, caso de demonstração de Rui Carneiro), `H-07` (`DEF-01`), `H-10`, `H-12`, `H-13`, `F-18`, `F-29` (`DEF-03`), `H-14`, `F-19`, `F-30` (`DEF-04`).
- **FAIL em `gap_cases_cp6` (9):** `F-36`, `F-37`, `F-38`, `F-39`, `F-41`, `F-42` (`DEF-03`), `F-40`, `F-43` (`DEF-01`), `F-46` (`DEF-04`).

---

## Comparação com `RUN-CP6-20261205-183401` (`comparacao_run_eduardo.txt`)
- `final_cases.json`: **0 divergências** em 30 casos (`20 PASS / 10 FAIL`).
- `gap_cases_cp6.json`: **0 divergências** em 19 casos (`10 PASS / 9 FAIL`).
- Todos os 4 defeitos (`DEF-01` a `DEF-04`) foram reproduzidos de forma independente na máquina de Rui Carneiro, sem nenhum sintoma novo.
