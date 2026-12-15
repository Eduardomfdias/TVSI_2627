Controlos de processo — comparação Python 3.9.6 (CP04) vs Python 3.12.16 (RUN-CP6-20261205-183401)

| ID | Controlo | CP04 (3.9.6) | CP06 (3.12.16) | Igual? |
|---|---|---|---|---|
| P-BR05-01 | BR05-DET-01 — Repetibilidade dos resultados (determinismo) | PASS | PASS | sim |
| P-BR05-02 | BR05-RES-02 — Ausência de estado residual entre chamadas | PASS | PASS | sim |
| P-BR05-03 | BR05-MUT-03 — Ausência de mutações observáveis | PASS | PASS | sim |
| P-BR05-04 | BR05-EXT-04 — Ausência de efeitos secundários externos delimitados (I/O, ambiente e ficheiros diretos de app/) | PASS | PASS | sim |
| P-ROB-01 | Runner invoked without arguments | exit 2, PASS | exit 2, PASS | sim (exit e mensagem idênticos) |
| P-ROB-02 | Runner invoked with non-existent file | exit 2, PASS | exit 2, PASS | sim (exit e mensagem idênticos) |
| P-ROB-03 | Runner invoked with malformed JSON syntax | exit 2, PASS | exit 2, PASS | sim (exit e mensagem idênticos) |
| P-ROB-04 | Runner invoked with duplicate case IDs | exit 2, PASS | exit 2, PASS | sim (exit e mensagem idênticos) |
| P-ROB-05 | Runner invoked with non-list JSON root | exit 2, PASS | exit 2, PASS | sim (exit e mensagem idênticos) |

Global BR-05: CP04 PASS · CP06 PASS. Global runner: CP04 PASS · CP06 PASS.
