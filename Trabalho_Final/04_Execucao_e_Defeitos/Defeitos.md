# Relatórios de defeito, build T08-B1.0
Extraídos da folha *Defects* do workbook.

## DEF-01
weight=20000 (limite superior válido) devolvido como INVALID — testes de suporte: H-07 · suporte CP06 (RUN-CP6-20261205-183401): F-40, F-43, H-07.

**Regra / build / ambiente:** BR-01, BR-02 / T08-B1.0 / Python 3.12

**Reprodução:** Setup: cópia limpa de app/ (T08-B1.0, SHA-256 693d5db5, commit 9d9f950), Python 3.12, cwd = app/. Comando: python -E -s -c "from shipping import quote; print(quote(20000, 'LOCAL', False))". Input JSON: {"weight": 20000, "zone": "LOCAL", "express": false}. Observado: {'status': 'INVALID', 'fee': None}

**Esperado:** {"status": "OK", "fee": 12}

**Observado:** {"status": "INVALID", "fee": null}

**Evidência:** reproducoes_isoladas.txt#DEF-01

**Severidade:** Alta / rejeita encomendas válidas no limite máximo do serviço

**Estado:** Confirmed · Reproduced 2026-11-22, RUN-CP5-20261122-212810, 3/3 processos novos (tester: Eduardo Dias, confirmado em 06-12-2026) · Reconfirmed 2026-12-05, RUN-CP6-20261205-183401 (tester: Eduardo Dias)

## DEF-02
weight=1000 (limite superior do escalão 1) cobrado com base de 8 € em vez de 5 € — testes de suporte: AI-06 (oráculo corrigido), H-03 · suporte CP06 (RUN-CP6-20261205-183401): H-03.

**Regra / build / ambiente:** BR-02 / T08-B1.0 / Python 3.12

**Reprodução:** Setup: cópia limpa de app/ (T08-B1.0, SHA-256 693d5db5, commit 9d9f950), Python 3.12, cwd = app/. Comando: python -E -s -c "from shipping import quote; print(quote(1000, 'LOCAL', False))". Input JSON: {"weight": 1000, "zone": "LOCAL", "express": false}. Observado: {'status': 'OK', 'fee': 8}

**Esperado:** {"status": "OK", "fee": 5}

**Observado:** {"status": "OK", "fee": 8}

**Evidência:** reproducoes_isoladas.txt#DEF-02

**Severidade:** Média-Alta / sobrecobrança de 3 € numa fronteira válida da tabela de preços

**Estado:** Confirmed · Reproduced 2026-11-22, RUN-CP5-20261122-212810, 3/3 processos novos (tester: Eduardo Dias, confirmado em 06-12-2026) · Reconfirmed 2026-12-05, RUN-CP6-20261205-183401 (tester: Eduardo Dias)

## DEF-03
Zona REMOTE devolve fee sem a tarifa base (ex.: 4 em vez de 9) — testes de suporte: AI-05 (oráculo corrigido), AI-12, H-10, H-12, H-13, F-18, F-29 · suporte CP06 (RUN-CP6-20261205-183401): F-36, F-37, F-38, F-39, F-41, F-42, H-10, H-12, H-13, F-18, F-29.

**Regra / build / ambiente:** BR-03 / T08-B1.0 / Python 3.12

**Reprodução:** Setup: cópia limpa de app/ (T08-B1.0, SHA-256 693d5db5, commit 9d9f950), Python 3.12, cwd = app/. Comando: python -E -s -c "from shipping import quote; print(quote(500, 'REMOTE', False))". Input JSON: {"weight": 500, "zone": "REMOTE", "express": false}. Observado: {'status': 'OK', 'fee': 4}

**Esperado:** {"status": "OK", "fee": 9}

**Observado:** {"status": "OK", "fee": 4}

**Evidência:** reproducoes_isoladas.txt#DEF-03

**Severidade:** Crítica / subfaturação em todas as encomendas REMOTE com status OK

**Estado:** Confirmed · Reproduced 2026-11-22, RUN-CP5-20261122-212810, 3/3 processos novos (tester: Eduardo Dias, confirmado em 06-12-2026) · Reconfirmed 2026-12-05, RUN-CP6-20261205-183401 (tester: Eduardo Dias)

## DEF-04
REMOTE + express acima de 5000 g devolve OK em vez de UNAVAILABLE — testes de suporte: AI-09 (oráculo corrigido), H-14, F-19, F-30 · suporte CP06 (RUN-CP6-20261205-183401): F-46, H-14, F-19, F-30. Delimitação CP06 (black-box): sintoma observado em 5001, 6000, 8000 e 10000 g; 10001, 12500 e 15000 g devolvem UNAVAILABLE (correto); 20000 g fica mascarado por DEF-01.

**Regra / build / ambiente:** BR-04, BR-05 / T08-B1.0 / Python 3.12

**Reprodução:** Setup: cópia limpa de app/ (T08-B1.0, SHA-256 693d5db5, commit 9d9f950), Python 3.12, cwd = app/. Comando: python -E -s -c "from shipping import quote; print(quote(5001, 'REMOTE', True))". Input JSON: {"weight": 5001, "zone": "REMOTE", "express": true}. Observado: {'status': 'OK', 'fee': 10}

**Esperado:** {"status": "UNAVAILABLE", "fee": null}

**Observado:** {"status": "OK", "fee": 10}

**Evidência:** reproducoes_isoladas.txt#DEF-04

**Severidade:** Alta / aceita um serviço que a regra declara indisponível e cobra uma fee parcial

**Estado:** Confirmed · Reproduced 2026-11-22, RUN-CP5-20261122-212810, 3/3 processos novos (tester: Eduardo Dias, confirmado em 06-12-2026) · Reconfirmed 2026-12-05, RUN-CP6-20261205-183401 (tester: Eduardo Dias)

## DATA-01
Fixture IA: AI-05 espera fee=4 (omite a base); falso PASS no runner

**Regra / build / ambiente:** BR-02, BR-03 / ai_candidates.json#AI-05

**Reprodução:** Executar ai_candidates.json original; comparar expected de AI-05 com o oráculo das BR

**Esperado:** {"status": "OK", "fee": 9}

**Observado:** expected da IA: {"status": "OK", "fee": 4}

**Evidência:** ai_candidates.RUN-CP5-20261122-212810.results.json#AI-05

**Severidade:** Média / expectativa coincide com o output defeituoso e esconde DEF-03

**Estado:** Data defect (fixture IA) — rejeitado

## DATA-02
Fixture IA: AI-06 espera fee=8 para 1000 g; falso PASS no runner

**Regra / build / ambiente:** BR-02 / ai_candidates.json#AI-06

**Reprodução:** Executar ai_candidates.json original; comparar expected de AI-06 com o oráculo das BR

**Esperado:** {"status": "OK", "fee": 5}

**Observado:** expected da IA: {"status": "OK", "fee": 8}

**Evidência:** ai_candidates.RUN-CP5-20261122-212810.results.json#AI-06

**Severidade:** Média / expectativa coincide com o output defeituoso e esconde DEF-02

**Estado:** Data defect (fixture IA) — rejeitado

## DATA-03
Fixture IA: AI-09 espera OK/22 para serviço indisponível

**Regra / build / ambiente:** BR-04 / ai_candidates.json#AI-09

**Reprodução:** Executar ai_candidates.json original; comparar expected de AI-09 com o oráculo das BR

**Esperado:** {"status": "UNAVAILABLE", "fee": null}

**Observado:** expected da IA: {"status": "OK", "fee": 22}

**Evidência:** ai_candidates.RUN-CP5-20261122-212810.results.json#AI-09

**Severidade:** Alta / FAIL do runner por expectativa errada, não por deteção; revisto para F-19

**Estado:** Data defect (fixture IA) — revisto (F-19)

## NOTA-01
AI-10 é duplicado exato de AI-01 (redundância, não defeito)

**Regra / build / ambiente:** BR-08 / ai_candidates.json#AI-10

**Reprodução:** Comparação de inputs dentro da suite IA

**Esperado:** -

**Observado:** -

**Evidência:** t6_comparacao.json

**Severidade:** n/a / redundância

**Estado:** Não é defeito

## NOTA-02
Observação de inspeção de código (CP02), NÃO usada como oráculo nem como causa-raiz nos relatórios acima

**Regra / build / ambiente:** -

**Reprodução:** O grupo leu shipping.py no CP02; essa leitura contraria o âmbito black-box do charter (CP01). Registado como limitação.

**Esperado:** -

**Observado:** -

**Evidência:** Trabalho_CP2/CP2.md §9

**Severidade:** n/a

**Estado:** Limitação de processo

## NOTA-03
CP06: nenhum defeito novo. Os 9 FAIL de gap_cases_cp6 classificam-se por sintoma em DEF-01, DEF-03 e DEF-04 (não há DEF-05).

**Regra / build / ambiente:** BR-01..BR-05 / T08-B1.0 / Python 3.12.16

**Reprodução:** Ver Trabalho_CP6/runs/RUN-CP6-20261205-183401/classificacao_fails_gap.txt

**Esperado:** -

**Observado:** -

**Evidência:** classificacao_fails_gap.txt (RUN-CP6-20261205-183401)

**Severidade:** n/a

**Estado:** Informativo
