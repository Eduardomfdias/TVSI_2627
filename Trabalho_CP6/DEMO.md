# Guião de demonstração — aula de 9 de dezembro de 2026 · Grupo 5

Objetivo: cada membro reproduz um caso ao vivo, numa cópia limpa, e explica-o a partir das regras de negócio (BR) e nunca a partir do código.
Duração prevista: cerca de 10 minutos.

## Preparação (antes da aula, por quem projeta)

```bash
cd TVSI_2627
/opt/homebrew/bin/python3.12 --version          # tem de ser 3.10+ (BR-06)
bash Trabalho_CP6/tools/demo.sh                   # corre os casos um a um (Enter entre casos)
```

O script copia `shipping.py` e `run_cases.py` da baseline para uma pasta temporária e corre lá cada caso. Não escreve nada no pacote do docente. O ensaio de 05-12-2026 está em `evidence/demo_ensaio_20261205.txt`.

Reprodução manual de um caso (alternativa ao script):

```bash
D=$(mktemp -d); cp TVSI_T08_Students_B1.0/app/{shipping.py,run_cases.py} "$D"; cd "$D"
echo '[{"id":"H-07","input":{"weight":20000,"zone":"LOCAL","express":false},"expected":{"status":"OK","fee":12}}]' > demo.json
/opt/homebrew/bin/python3.12 -E -s run_cases.py demo.json; echo "exit=$?"
```

---

## Sequência T08 a mostrar (Eduardo abre, 1–2 min)

1. **Suite humana congelada primeiro, mostrada como artefacto separado.** Abrir `Trabalho_CP6/baseline_humana/README.md`: H-01..H-16, commit `54ec4d3` (30/10), anterior à revisão IA (`5f9567e`, 8/11), sem alterações desde então. Dizer sempre as três camadas: **(a)** suite humana original H-01..H-16; **(b)** adições pós-revisão IA F-17..F-30; **(c)** casos de lacuna F-31..F-49. O H-ENV é só a verificação de ambiente. Os casos da demo H-03, H-07, H-10 e H-14 são todos da camada (a).
2. **Revisão dos candidatos IA.** Os 12 candidatos foram tratados como afirmações a verificar: 2 aceites, 1 revisto e 9 rejeitados. O AI-05 e o AI-06 dão **falsos PASS**, porque a expectativa errada coincide com o defeito. O AI-09 tem uma **expectativa errada** e falha pela razão errada (ver Érica e o bloco final).
3. **Comparação de suites com o mesmo tamanho** (12 contra 12). A suite humana cobre 8 de 10 fronteiras, não tem expectativas erradas e deteta DEF-01, DEF-02 e DEF-03. A suite IA cobre 3 fronteiras, tem 3 expectativas erradas e, com as expectativas originais, só deteta o DEF-03. Esta conclusão vale apenas para este material curado (AI_PROVENANCE).

---

## Eduardo Dias — DEF-01 (H-07)

| Item | Valor |
|---|---|
| Caso | H-07 |
| Input | `{"weight": 20000, "zone": "LOCAL", "express": false}` |
| Regra | BR-01 (peso válido de 1 a 20000 **inclusive**) e BR-02 (escalão 5001–20000) |
| Esperado (à mão) | Peso válido, base 12 €, LOCAL soma 0 €, sem express. Total **OK / 12 €** |
| Observado no RUN-CP6 | `{"status": "INVALID", "fee": null}` · FAIL |
| Evidência | `runs/RUN-CP6-20261205-183401/results/final_cases.RUN-CP6-20261205-183401.results.json#H-07` · reproduções: `Trabalho_CP5/runs/RUN-CP5-20261122-212810/reproducoes_isoladas.txt` |

Frases a saber dizer:
- "A BR-01 diz 1 a 20000 inclusive, por isso 20000 é válido e devia custar 12 €. A aplicação recusa-o."
- "É o mesmo sintoma em F-40 e F-43, todos contam como um único defeito, o DEF-01."
- "Severidade alta: recusa encomendas válidas no limite do serviço."

## Rui Carneiro — DEF-02 (H-03)

| Item | Valor |
|---|---|
| Caso | H-03 |
| Input | `{"weight": 1000, "zone": "LOCAL", "express": false}` |
| Regra | BR-02 (5 € para 1–1000 g **inclusive**) |
| Esperado (à mão) | 1000 g ainda está no 1.º escalão, base 5 € + LOCAL 0 € = **OK / 5 €** |
| Observado no RUN-CP6 | `{"status": "OK", "fee": 8}` · FAIL |
| Evidência | `final_cases.RUN-CP6-20261205-183401.results.json#H-03` |

Frases a saber dizer:
- "1000 é a fronteira superior do primeiro escalão. A aplicação já cobra a tarifa do segundo."
- "O candidato AI-06 tem este mesmo input, mas espera 8, e por isso dá um PASS enganador. É o DATA-02."
- "Fui eu que validei as expectativas dos casos F-31 a F-49 a 5 de dezembro, antes da execução."

## Beatriz Barbosa — DEF-03 (H-10)

| Item | Valor |
|---|---|
| Caso | H-10 |
| Input | `{"weight": 500, "zone": "REMOTE", "express": false}` |
| Regra | BR-02 (base 5 €) e BR-03 (REMOTE +4 €) |
| Esperado (à mão) | **5 € + 4 € = 9 €** · OK / 9 |
| Observado no RUN-CP6 | `{"status": "OK", "fee": 4}` · FAIL |
| Evidência | `final_cases.RUN-CP6-20261205-183401.results.json#H-10` · `runs/RUN-CP6-20261205-183401/classificacao_fails_gap.txt` |

Frases a saber dizer:
- "Em REMOTE a fee devolvida não inclui a base: dá 4 sem express e 10 com express, qualquer que seja o peso."
- "No CP06 os casos F-36 a F-39, F-41 e F-42 mostraram o mesmo sintoma em todos os escalões. Não é um defeito novo, é suporte ao DEF-03."
- "É o mais grave (crítica), porque afeta todas as encomendas REMOTE. O AI-05 espera 4 e esconde-o (DATA-01)."

## Érica Moreira — DEF-04 (H-14) + AI-09 / DATA-03

| Item | Valor |
|---|---|
| Caso | H-14 |
| Input | `{"weight": 5001, "zone": "REMOTE", "express": true}` |
| Regra | BR-04 (REMOTE express indisponível acima de 5000 g) e BR-05 (sem fee parcial) |
| Esperado (à mão) | 5001 > 5000, REMOTE e express, logo **UNAVAILABLE / null** (não se calcula fee) |
| Observado no RUN-CP6 | `{"status": "OK", "fee": 10}` · FAIL |
| Evidência | `final_cases.RUN-CP6-20261205-183401.results.json#H-14` |

| Item | AI-09 (candidato IA) |
|---|---|
| Input | `{"weight": 6000, "zone": "REMOTE", "express": true}` |
| Expectativa da IA | `OK / 22` (12 + 4 + 6, como se o serviço estivesse disponível) |
| Esperado pelas BR | **UNAVAILABLE / null** (6000 > 5000). Por isso o caso foi **revisto** e passou a F-19 |
| Observado | `{"status": "OK", "fee": 10}`. O AI-09 dá FAIL, mas por comparar com 22, que está errado |
| Evidência | `Trabalho_CP5/runs/RUN-CP5-20261122-212810/results/ai_candidates.RUN-CP5-20261122-212810.results.json#AI-09` · F-19 em `final_cases.RUN-CP6-…#F-19` |

Frases a saber dizer:
- "A 5000 g o serviço ainda está disponível. Acima disso a regra manda UNAVAILABLE, e a aplicação vende o serviço por 10 €."
- "O AI-09 falha no runner, mas a expectativa dele também está errada. Um FAIL contra uma expectativa errada não prova nada, por isso registámos DATA-03 e criámos o F-19 com a expectativa certa."
- "No CP06 os pontos neutros 12500 e 15000 deram UNAVAILABLE. O sintoma observado vai de 5001 a 10000 g, nos pontos que testámos."

---

## Bloco final (todos, 1 min) — falsos PASS

Mostrar os resultados do script para AI-05 e AI-06: **PASS** com exit code 0, embora as BR deem 9 € e 5 €.

Frase-chave (dita por todos, é o ponto central da T08): **"Um PASS de um teste gerado pela IA não valida o oráculo. O AI-05 e o AI-06 passam porque a expectativa errada coincide com o defeito (DATA-01 e DATA-02). Só a expectativa derivada das BR mostra o problema."** (BR-07: "A match to a WRONG expected value is not evidence of correctness".)

Isto vale só para estes 12 candidatos, que foram curados pelo docente. Não tiramos nenhuma conclusão sobre a capacidade da IA em geral.

## Perguntas prováveis

- *Corrigiram a aplicação?* Não. O enunciado manda manter o objeto de teste inalterado. O sucesso mede-se pelo desenho e pelas evidências, não pelo número de PASS.
- *Como sabem que a expectativa está certa?* Foi derivada à mão das BR, conferida pelo `oracle.py` (que não importa `shipping.py`) e validada por um membro do grupo com nome e data.
- *Leram o código?* No CP02 sim, e isso está declarado como limitação. Os relatórios de defeito descrevem apenas sintomas.
