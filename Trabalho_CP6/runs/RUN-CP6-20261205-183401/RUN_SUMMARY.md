# RUN-CP6-20261205-183401 — Execução oficial CP06

- Run ID: RUN-CP6-20261205-183401
- Data: 2026-12-05T18:34:01Z
- SO: macOS 27.2.1 (arm64)
- Python: 3.12.16 (`/opt/homebrew/bin/python3.12`)
- Comando: `/opt/homebrew/bin/python3.12 -E -s run_cases.py <suite>.json` (cwd = cópia limpa `app/`)
- Build: T08-B1.0
- Tester: Eduardo Dias. A execução foi feita pela sessão Claude Code na máquina de Eduardo Dias, a pedido dele.
- Desenho dos gap cases: congelado no commit `6f82aab` antes da execução. Os SHA-256 foram verificados antes de correr (`../../evidence/sha256_desenho_congelado.txt`). Validação humana: Rui, 05-12-2026 (`../../validacao_gap_cases.md`).
- Nota: o commit do desenho ficou no `main` e não no branch `cp06` que o prompt previa. A ordem desenho → validação → execução foi respeitada.

## Isolamento e integridade
- `shipping.py` e `run_cases.py` foram copiados de `TVSI_T08_Students_B1.0/app/` para `app/` (sem `__pycache__`). Na pasta do docente não se escreveu nada.
- SHA-256 de `shipping.py` (`693d5db5…`) e de `run_cases.py` (`36e1f231…`): iguais no commit `9d9f950`, na working tree e na cópia, antes e depois (`sha256_before.txt`, `sha256_after.txt`).
- Cada suite foi copiada para `app/`, executada e depois retirada. O `.results.json` foi movido para `results/` com o Run ID no nome.

## Resultados por suite
| Suite | Casos | PASS | FAIL | BLOCKED | Exit code | Ficheiro |
|---|---:|---:|---:|---:|---:|---|
| gap_cases_cp6.json (F-31..F-49) | 19 | 10 | 9 | 0 | 1 | `results/gap_cases_cp6.RUN-CP6-20261205-183401.results.json` |
| final_cases.json (H-01..H-16 + F-17..F-30) | 30 | 20 | 10 | 0 | 1 | `results/final_cases.RUN-CP6-20261205-183401.results.json` |

FAIL nos gap cases: F-36, F-37, F-38, F-39, F-40, F-41, F-42, F-43, F-46.
FAIL na final: H-03, H-07, H-10, H-12, H-13, H-14, F-18, F-19, F-29, F-30 (iguais ao CP05).

## Classificação black-box dos FAIL dos gap cases (`classificacao_fails_gap.txt`)
| Sintoma | Casos | Defeito |
|---|---|---|
| REMOTE com status OK devolve fee sem a base (4 sem express, 10 com express) | F-36, F-37, F-38, F-39, F-41, F-42 | DEF-03 |
| weight=20000 devolvido como INVALID (também em REMOTE) | F-40, F-43 | DEF-01 |
| REMOTE + express acima de 5000 g devolve OK/10 | F-46 | DEF-04 |

Não apareceu nenhum sintoma novo. Não há DEF-05 e, por isso, não foram necessárias novas reproduções isoladas.

**Delimitação de DEF-04 (só pelo comportamento observado):** em REMOTE + express, o OK/10 indevido aparece em 5001, 6000, 8000 e 10000 g (H-14, F-19, F-30, F-46). Em 10001, 12500 e 15000 g (F-47, F-48, F-49) o resultado é UNAVAILABLE, como a BR-04 exige. Em 20000 g o sintoma fica escondido por DEF-01 (F-43 devolve INVALID). Os pontos neutros F-48 e F-49 confirmam que o sintoma não se estende a toda a partição acima de 5000 g. A mudança observada dá-se entre 10000 e 10001. Mesmo assim, só foram testados pontos isolados, e o interior 5001–10000 não foi testado de forma exaustiva. Os valores 10000 e 10001 (F-46 e F-47) foram escolhidos com conhecimento prévio do código (CP02), o que já estava declarado como limitação. F-48 e F-49 são neutros.

## Regressão face ao CP05 (`comparacao_cp5.txt`)
`final_cases` comparada caso a caso com RUN-CP5-20261122-212810 (input, expected, actual, verdict): sem divergências, 20 PASS / 10 FAIL nos dois runs.

## Controlos de processo em Python 3.12.16 (`process/`)
| Controlo | Resultado CP06 | CP04 (3.9.6) |
|---|---|---|
| P-BR05-01..04 (`tools/verify_br05_independence_cp6.py`) | 4/4 PASS | 4/4 PASS |
| P-ROB-01..05 (`tools/runner_robustness_cp6.py`) | 5/5 PASS (exit 2, mensagens idênticas) | 5/5 PASS |

Detalhe em `process/comparacao_controlos_39_vs_312.md`. Os scripts originais do CP03/CP04 não foram alterados (ver `../../tools/README_CP6_tools.md`).

## Exit codes (`exit_codes.txt`)
gap_cases_cp6=1 · final_cases=1 · br05=0 · runner_robustness=0
