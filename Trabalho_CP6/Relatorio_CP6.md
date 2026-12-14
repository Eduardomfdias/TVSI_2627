# Relatório CP06 — material para o documento Word

Este ficheiro tem duas partes. A **Parte A** lista as correções a fazer nos capítulos que já estão no Word (versão entregue no CP05, 71 páginas). A **Parte B** é o texto do novo capítulo do CP06, pronto a colar, já com a numeração que fica depois de inserido.

Antes de colar, convém ter em conta uma coisa. O professor pediu em três checkpoints seguidos (CP01, CP03 e CP04) relatórios mais curtos e artefactos que evoluam, e o CP06 pede um **rascunho de relatório de 4–6 páginas**. Esse rascunho já existe em `Trabalho_CP6/Relatorio_Final_rascunho.md` (1872 palavras no corpo). Para o CP06, o mais seguro é entregar esse rascunho como relatório principal e o documento cumulativo de 71 páginas, já com o capítulo CP06, como anexo histórico.

---

# Parte A — Correções a fazer nos capítulos existentes

As correções estão por ordem de gravidade. As três primeiras contradizem o enunciado ou o feedback do professor e devem ser feitas antes de dia 9.

## A1. Correção dos defeitos em `shipping.py` (erro de âmbito)

O enunciado diz "You are testing supplied software, not developing an application", e o pacote exige manter o objeto de teste inalterado. O CP05 planeou corrigir a aplicação em vários sítios:

| Local no Word | Texto atual | Correção |
|---|---|---|
| §10.2.4, último parágrafo | "correção prevista para o CP06, sujeita a regressão completa…" | "Os defeitos permanecem abertos e reproduzíveis. A correção de `shipping.py` está fora do âmbito do trabalho, que é testar o software fornecido sem o alterar." |
| §10.6.2, "Trabalho ainda não iniciado" | "Correção da implementação de shipping.py e respetiva regressão completa (tarefa de CP06)." | Apagar o item, ou acrescentar a nota "(retirado no CP06: fora do âmbito; ver §11.1)". |
| Tabela 40, linhas P0 "Resolver os quatro defeitos…" e P1 "Re-executar suites completas após correções… 100% PASS… exit code 0" | — | Riscar as duas linhas e acrescentar a nota "Retiradas no CP06 (ver §11.1). Um exit code 1 é o resultado esperado quando a suite deteta defeitos reais." |
| §10.7.3, pendências | "Correção dos quatro defeitos confirmados (DEF-01 a DEF-04) em shipping.py, com regressão completa…" | Apagar e acrescentar a mesma nota. |
| §10.6.4, Beatriz, "Trabalho pendente" | "reconciliação dos resultados após a correção de defeitos em CP06" | "reconciliação final dos resultados no CP06". |

## A2. Causas no código ainda presentes no texto (black-box)

O professor pediu no CP02 para distinguir falhas observadas de causas supostas. As notas "(CP05)" já cobrem a Tabela 27 e a §9.4.1, mas há sítios que continuam sem nota:

| Local no Word | Texto atual | Correção |
|---|---|---|
| Tabela 20, R1 e R2 | "Limiar de UNAVAILABLE incorreto (>10000 em vez de >5000)"; "Off-by-one no limite superior…" | R1: "REMOTE + express acima de 5000 g devolve OK em vez de UNAVAILABLE". R2: "20000 g rejeitado como inválido (DEF-01); 1000 g cobrado no escalão de 8 € (DEF-02)". |
| §8.3.3, "Nota F-20" | "a aplicação verifica type(express) is not bool, rejeitando inteiros…" | "Nota F-20 (express=1): PASS. A aplicação devolve INVALID, como a BR-01 exige ('an actual boolean')." |
| §8.6, 4.º ponto | "DEF-03 (sobrescrita de fee REMOTE), e DEF-04 (limiar de disponibilidade >10000)" | "DEF-03 (fee REMOTE sem a base) e DEF-04 (REMOTE express acima de 5000 g devolve OK)". |
| §9.2.1, F-29 e F-30 | "(sobrescrita em vez de acumulação da tarifa REMOTE)"; "(limiar de 10000g em vez de 5000g)" | Apagar os parêntesis e deixar "expõe DEF-03" / "expõe DEF-04". |
| §9.4.1 (inteiro) | Localização, linha e causa-raiz de cada defeito | Para o relatório final, substituir pelo conteúdo da Tabela 36 ou deixar só a nota. Ter "linha 3", "linha 7" no corpo do texto contradiz o charter. |

## A3. Generalizações sobre a IA (feedback CP03)

| Local no Word | Texto atual | Correção |
|---|---|---|
| §8.5.2, 1.º parágrafo | "Nenhum dos defeitos DEF-01 a DEF-04… foi descoberto por um candidato IA" | Está errado, como a Tabela 33 (#6) já reconhece: o AI-12 deteta o DEF-03. Escrever: "Com as expectativas originais, só o AI-12 deteta um defeito (DEF-03)." |
| §8.5.2, último parágrafo | "A IA funcionou como complemento de cobertura, não como substituto do raciocínio de teste." | "Neste conjunto de 12 candidatos, os casos aceites complementaram a cobertura." |
| §8.5.3, 3.º ponto | "Candidatos IA são mais fiáveis a identificar quadrantes… o valor da IA está em sugerir onde testar…" | Apagar, ou limitar a: "Neste conjunto curado, os candidatos aceites cobriram quadrantes em falta, mas três tinham expectativas erradas." |
| §8.5.1 | "contribuição líquida da IA à suite final" | Acrescentar "neste conjunto curado pelo docente". |

## A4. Erros factuais e pendências antigas

| Local no Word | Problema | Correção |
|---|---|---|
| §9.2.1, F-28 | "tarifa de tier 3 (6€)" | "tarifa de tier 3 (12 €)". |
| Tabela 5 (§6.1.1) | "Folha de cálculo: aplicação e versão por confirmar pelo grupo", pendente desde o CP01 e pedido pelo professor | Preencher com a aplicação e a versão que usam (por exemplo Microsoft Excel para Mac, versão X). Acrescentar "Python de execução conforme: 3.12.16 (desde o CP05)". |
| Resumo, parágrafo CP04 | "com cobertura integral dos requisitos BR-01 a BR-08" | Acrescentar "(revisto no CP05: 48/79 ligações executadas)". |
| §10.6.4, Rui, "Trabalho pendente" | "validação formal dos casos de lacuna F-31 a F-47" | Feito a 05-12-2026 (ver §11.3). |
| §12, Tabela 42 | "Os casos F-31 a F-47 aguardam conferência manual nominal" | "Validados por Rui Carneiro a 05-12-2026, antes da execução." Acrescentar uma linha CP06 (ver §11.10). |
| §7.4 / 7.4.1 | O título 7.4.1 diz "DEF-01", mas o parágrafo por baixo introduz os quatro defeitos, e DEF-02 a DEF-04 não têm subsecção | Passar o parágrafo para 7.4 e criar 7.4.1 a 7.4.4, um por defeito. |
| Tabela 22 | Colunas tão estreitas que "Weight", "Candidato" e os IDs aparecem partidos | Pôr a página em horizontal ou reduzir as colunas (por exemplo, juntar Oracle Status/Fee numa só). |

## A5. Linguagem e tamanho

- Em §9.6.2 ("equipa de auditoria"), §10.7.3 ("Declaração de Aprovação com Pendências Explicitamente Identificadas") e nos títulos de "Declaração Final de Conformidade e Fecho", o tom é de auditoria formal. Basta "O grupo considera o CP0x concluído, com as pendências seguintes".
- O feedback do CP04 pede para "substantially shorten the final report, relying on the workbook and supporting artefacts". As tabelas que só repetem o workbook (Tabelas 13, 25, 26, 38) podem passar para anexo ou ser substituídas por "ver folha X do workbook".
- Atualizar o Índice e o Índice de Tabelas depois de inserir o capítulo 11.

---

# Parte B — Capítulo a inserir (depois do capítulo 10)

Com a inserção, a numeração passa a ser: **11. CP06**, **12. Declaração de Utilização de IA** (antigo 11) e **13. Anexos** (antigo 12). As tabelas começam na 44, e as antigas 42 e 43 passam a 54 e 55.

Acrescentar também ao **Resumo**, depois do parágrafo do CP05:

> No CP06 – Near-final Review and Demonstration, o grupo respondeu ao feedback dos checkpoints anteriores. A suite humana original (H-01 a H-16) passou a ser um artefacto separado, e foi retirada do plano a correção de `shipping.py`, que contrariava o enunciado. Os 19 casos de lacuna (F-31 a F-49) foram validados por um membro do grupo e executados em Python 3.12.16, com 10 PASS e 9 FAIL e nenhum defeito novo. Os controlos de independência e de robustez do runner foram repetidos em ambiente conforme, e a suite final repetiu o resultado do CP05 caso a caso. Todas as 95 ligações requisito–teste ficaram executadas. Foram ainda preparados o rascunho do relatório final de 4–6 páginas e o guião da demonstração.

---

## 11. CP06 – Near-final Review and Demonstration

O CP06 teve três objetivos: responder ao feedback do docente, fechar as pendências do CP05 e preparar a demonstração de 9 de dezembro. Todas as execuções deste checkpoint correram no run `RUN-CP6-20261205-183401`, em Python 3.12.16 e macOS 27.2.1 (arm64), numa cópia limpa da pasta `app/`. O SHA-256 de `shipping.py` e de `run_cases.py` é igual antes e depois. O tester foi Eduardo Dias, com sessões Claude Code na sua máquina.

### 11.1. Resposta ao feedback do docente

Tabela 44 – Feedback dos checkpoints anteriores e ação no CP06

| Feedback | Checkpoint | Ação no CP06 |
|---|---|---|
| Preservar a suite humana original congelada como artefacto separado e distingui-la das adições posteriores | CP02, CP03, CP04 | Criada a pasta `Trabalho_CP6/baseline_humana/` com a suite H-01 a H-16 (§11.2). Os testes passam a apresentar-se em três camadas |
| Não generalizar conclusões sobre a IA a partir de um conjunto curado de 12 candidatos | CP03 | Conclusões limitadas a este material, no relatório e na demonstração. Corrigidas as frases dos §8.5.2 e §8.5.3 (Parte A3) |
| Um teste da IA com PASS não tem necessariamente um oráculo correto | CP04 | Destacado no relatório e na demonstração: AI-05 e AI-06 passam no runner com expectativas erradas (DATA-01, DATA-02) |
| Distinguir falhas observadas de causas supostas na implementação | CP02 | Defeitos descritos só por sintoma. Retiradas as referências ao código que restavam (Parte A2) |
| Relatório mais curto, apoiado no workbook e nas evidências | CP01, CP03, CP04 | Rascunho do relatório final com 1872 palavras no corpo. O detalhe fica no workbook e nos ficheiros de evidência |
| Resolver a versão do Python e repetir a verificação de ambiente | CP01, CP02 | Resolvido no CP05 (Python 3.12.16). No CP06 os controlos de processo também foram repetidos em 3.12.16 (§11.4) |

Foi ainda retirada uma prioridade do plano do CP05. A Tabela 40 previa como P0 "Resolver os quatro defeitos confirmados na aplicação", com correção em `shipping.py`, e como P1 chegar a 100% PASS com exit code 0. As duas foram retiradas. O enunciado diz que o grupo está a testar software fornecido e não a desenvolvê-lo, e o pacote exige manter o objeto de teste inalterado. Corrigir a aplicação apagaria as evidências dos defeitos. O sucesso do trabalho mede-se pela qualidade do desenho, das evidências e dos relatórios, não pelo número de PASS. Um exit code 1 é o resultado esperado quando a suite deteta defeitos reais.

### 11.2. Suite humana original como artefacto separado

A suite humana original tem 16 casos, H-01 a H-16, derivados apenas das regras de negócio. Foi congelada em `Trabalho_CP2/human_cases.json` no commit `54ec4d3` de 30/10/2026, antes da revisão dos candidatos IA (commit `5f9567e`, 8/11/2026), e não mudou desde então. A cópia de referência está em `Trabalho_CP6/baseline_humana/`, com o SHA-256 `18d6d524…7fca`. O caso H-ENV é a verificação de ambiente do pacote e não faz parte da suite desenhada.

A partir do CP06, os testes apresentam-se sempre em três camadas:

Tabela 45 – Camadas da suite de testes

| Camada | Casos | Origem | Momento |
|---|---|---|---|
| (a) Suite humana original | H-01 a H-16 | Grupo, só a partir das BR | CP02, congelada antes de abrir a IA |
| (b) Adições depois da revisão IA | F-17 a F-30 | 2 candidatos aceites, 1 revisto e 11 casos do grupo | CP03 e CP04 |
| (c) Casos de lacuna | F-31 a F-49 | Grupo, para fronteiras e partições em falta | Desenho no CP05 e CP06, execução no CP06 |

A comparação entre suites do mesmo tamanho (Tabela 39) usa apenas a camada (a), H-01 a H-12, contra AI-01 a AI-12.

### 11.3. Casos de lacuna F-31 a F-49

**Desenho.** Aos 17 casos do CP05 juntaram-se dois pontos interiores neutros para REMOTE com express acima de 5000 g, recomendados na §10.3.4. São o F-48 (12500 g) e o F-49 (15000 g), escolhidos só pela BR-04 e não pela leitura do código. O desenho dos 19 casos foi congelado no commit `6f82aab` antes de qualquer execução, e o SHA-256 foi verificado antes de correr.

**Validação.** As expectativas foram calculadas a partir do texto das BR e conferidas pelo oráculo `tools/oracle.py`, que não importa `shipping.py`. O oráculo não encontrou nenhuma divergência. Depois, Rui Carneiro reviu as derivações caso a caso e validou-as a 05-12-2026, sem contestar nenhuma. O registo está em `Trabalho_CP6/validacao_gap_cases.md`.

**Execução.** A suite deu 10 PASS e 9 FAIL (exit code 1).

Tabela 46 – Classificação dos FAIL dos casos de lacuna (só pelo sintoma)

| Sintoma observado | Casos | Defeito |
|---|---|---|
| REMOTE com OK devolve fee sem a base (4 € sem express, 10 € com express), em todos os escalões | F-36, F-37, F-38, F-39, F-41, F-42 | DEF-03 |
| 20000 g devolvido como INVALID, também em REMOTE | F-40, F-43 | DEF-01 |
| REMOTE + express acima de 5000 g devolve OK com fee 10 | F-46 | DEF-04 |

Os casos que passaram foram os cinco de tipos inválidos (F-31 a F-35), a precedência validação sobre disponibilidade (F-44), o ponto interior 19999 g (F-45) e três pontos de indisponibilidade (F-47, F-48 e F-49). **Não apareceu nenhum sintoma novo**, por isso não há DEF-05.

Quanto ao DEF-04, o resultado indevido aparece a 5001, 6000, 8000 e 10000 g. A 10001, 12500 e 15000 g a aplicação devolve UNAVAILABLE, como a regra exige. A 20000 g o sintoma fica escondido pelo DEF-01. Só foram testados pontos isolados, por isso a fronteira exata do sintoma não foi determinada. A escolha de 10000 e 10001 (F-46 e F-47) continua a ser uma limitação declarada (§10.4.4).

### 11.4. Regressão e controlos de processo em ambiente conforme

A suite final de 30 casos (camadas a e b) foi executada outra vez no mesmo run. Deu 20 PASS e 10 FAIL, sem nenhuma divergência caso a caso face ao `RUN-CP5-20261122-212810` (`comparacao_cp5.txt`).

Os controlos de processo, que no CP04 só tinham corrido em Python 3.9.6, foram repetidos em 3.12.16:

Tabela 47 – Controlos de processo (Python 3.9.6 no CP04 e 3.12.16 no CP06)

| Controlo | O que verifica | CP04 (3.9.6) | CP06 (3.12.16) |
|---|---|---|---|
| P-BR05-01 a 04 | Repetibilidade, ausência de estado residual, ausência de mutações e de efeitos externos (BR-05) | 4/4 PASS | 4/4 PASS |
| P-ROB-01 a 05 | Runner sem argumentos, ficheiro inexistente, JSON malformado, IDs duplicados, raiz não-lista: exit code 2 (BR-07) | 5/5 PASS | 5/5 PASS, mesmas mensagens |

Os scripts originais não foram alterados. As versões do CP06 estão em `Trabalho_CP6/tools/`, e as diferenças estão explicadas em `README_CP6_tools.md`.

### 11.5. Cobertura final

Tabela 48 – Cobertura requisito–teste no fim do CP06

| Requisito | Ligações desenhadas | Executadas | Variação face ao CP05 |
|---|---|---|---|
| R01 / BR-01 | 24 | 24 | +9 executadas (F-31 a F-35, F-40, F-43 a F-45) |
| R02 / BR-02 | 25 | 25 | +8 executadas |
| R03 / BR-03 | 17 | 17 | +7 executadas |
| R04 / BR-04 | 12 | 12 | +2 desenhadas (F-48, F-49), +7 executadas |
| R05 / BR-05 | 7 | 7 | +4 desenhadas (P-BR05-01 a 04), +6 executadas |
| R06 / BR-06 | 5 | 5 | +5 (P-ROB-01 a 05) |
| R07 / BR-07 | 5 | 5 | +5 (P-ROB-01 a 05) |
| R08 / BR-08 | 0 | 0 | Verificação documental (folha Technique e declaração de IA) |
| **Total** | **95** | **95** | **CP05: 79 desenhadas, 48 executadas** |

Ter todas as ligações executadas não demonstra que a aplicação está correta nem que não há outros defeitos. Mostra apenas que cada regra foi exercitada pelos testes desenhados.

### 11.6. Workbook

O workbook principal do CP06 é `Trabalho_CP6/TestResults_T08_CP06_template.xlsx`. Foi preenchido sobre o template do docente, com a estrutura intacta: folhas, cabeçalhos, tabelas, validações e fórmulas iguais ao original, e só o intervalo das tabelas foi alargado até à linha 300. Contém 59 casos e 234 execuções (incluindo o histórico CP02–CP06 e as 49 execuções individuais de Rui Carneiro no `RUN-CP6-RUI-20261209-095500`), com build, ambiente, tester, output observado e ficheiro de evidência em cada uma. As fórmulas da folha Coverage dão os valores da Tabela 48. A verificação automática (`tools/verificacao_consistencia.py`) confirmou que o relatório, os `.results.json` e o workbook coincidem.

O workbook submetido no CP05 ficou guardado sem alterações em `Trabalho_CP5/entregue/`. Na revisão confirmou-se que o tester do `RUN-CP5-20261122-212810` foi Eduardo Dias, como está nesse workbook. Uma nota intermédia que o atribuía a outro membro foi corrigida no `ENVIRONMENT.txt`, sem apagar o histórico.

### 11.7. Demonstração

Cada membro reproduz um caso ao vivo, numa cópia limpa da aplicação (`tools/demo.sh`), e explica o resultado esperado a partir das regras. Os quatro casos pertencem à camada (a).

Tabela 49 – Casos da demonstração

| Membro | Caso | Input | Esperado pelas BR | Observado | Defeito |
|---|---|---|---|---|---|
| Eduardo Dias | H-07 | 20000, LOCAL, false | OK / 12 € | INVALID / null | DEF-01 |
| Rui Carneiro | H-03 | 1000, LOCAL, false | OK / 5 € | OK / 8 € | DEF-02 |
| Beatriz Barbosa | H-10 | 500, REMOTE, false | OK / 5 + 4 = 9 € | OK / 4 € | DEF-03 |
| Érica Moreira | H-14 e AI-09 | 5001, REMOTE, true; 6000, REMOTE, true | UNAVAILABLE / null | OK / 10 € | DEF-04 e DATA-03 |

A demonstração termina com os candidatos AI-05 e AI-06. Os dois dão PASS no runner, embora as regras deem 9 € e 5 €, porque a expectativa errada coincide com o defeito. O guião completo, com comandos e frases-chave, está em `Trabalho_CP6/DEMO.md`. Foi ensaiado a 05-12-2026 (`evidence/demo_ensaio_20261205.txt`).

### 11.8. Limitações e riscos residuais

- Todas as execuções oficiais correram numa só máquina (macOS arm64). A reprodução noutra máquina está planeada antes da entrega final.
- O runner só lê JSON, por isso tipos que o JSON não representa (floats não finitos, tuplos) não foram testados.
- O grupo leu `shipping.py` no CP02, contra o âmbito do charter. Isso influenciou a escolha de F-46 e F-47. Os pontos F-48 e F-49 foram acrescentados por esse motivo, e os relatórios de defeito descrevem apenas sintomas.
- A partição REMOTE + express acima de 5000 g foi testada em pontos isolados, e a fronteira exata do sintoma do DEF-04 não foi determinada.
- O oráculo em Python foi escrito com apoio de IA. A independência foi mitigada com o cálculo manual a partir das BR e com a validação nominal antes da execução.
- O risco residual mais grave continua a ser o DEF-03, que cobra a menos todas as encomendas REMOTE, seguido do DEF-04 e do DEF-01.

### 11.9. Correções pendentes até à entrega final

Tabela 50 – Correções pendentes até 15/12/2026

| # | Correção | Responsável | Prazo | Critério de conclusão |
|---|---|---|---|---|
| 1 | Tratar o feedback de 9/12 no relatório final | Eduardo Dias (todos reveem a sua secção) | 13/12 | Cada comentário do docente tratado; corpo com 4–6 páginas |
| 2 | Reprodução noutra máquina | Érica Moreira | 12/12 | Run novo em Python 3.10+, com ambiente, SHA-256 e exit codes; resultados iguais caso a caso ou diferenças explicadas |
| 3 | Confirmar o workbook no Excel | Beatriz Barbosa | 13/12 | Coverage igual à Tabela 48, sem erros de fórmula |
| 4 | Apresentação de 15 minutos | Todos | 15/12 | Ensaio cronometrado; cada membro reproduz e explica o seu caso sem ajuda |
| 5 | Confirmar a linha de contribuições de cada membro | Cada membro; consolida Rui Carneiro | 13/12 | Confirmação escrita de cada um |
| 6 | Versão final em Word, ZIP e SHA-256 | Eduardo Dias | 15/12 | Baseline com `diff` limpo (só os dois `.results.json`); ZIP testado |

### 11.10. Contribuições individuais no CP06

Tabela 51 – Contribuições no CP06

| Membro | Trabalho realizado | Assistência de IA | Revisão humana |
|---|---|---|---|
| Eduardo Dias | Coordenação do CP06; operação do RUN-CP6 e dos controlos de processo; preparação do workbook e da demonstração; caso DEF-01 na demo | Claude Code para scripts, execução, workbook e rascunhos | Revisão dos resultados e do rascunho do relatório |
| Rui Carneiro | Validação nominal das expectativas F-31 a F-49 (05-12-2026); execução individual de 49 casos (`final_cases` 30 + `gap_cases_cp6` 19) no `RUN-CP6-RUI-20261209-095500` (09-12-2026, Python 3.9.6, 0 divergências); caso DEF-02 na demo | — | Conferência das derivações caso a caso |
| Érica Moreira | Caso DEF-04 e AI-09 na demo; reprodução noutra máquina (pendente) | — | — |
| Beatriz Barbosa | Caso DEF-03 na demo; confirmação do workbook (pendente) | — | — |

*(Cada membro confirma ou corrige a sua linha antes da entrega: tarefa 5 da Tabela 50.)*

---

## Linha a acrescentar à Declaração de Utilização de IA (capítulo 12, Tabela 54)

| Aspeto | Declaração |
|---|---|
| CP06 | Claude Code (Claude Opus 5.5) para acrescentar F-48 e F-49, verificar expectativas com `oracle.py`, preparar a tabela de validação, executar o RUN-CP6 e os controlos de processo, atualizar o workbook e redigir rascunhos (relatório final, demonstração, pendentes). Prompt arquivado em `Trabalho_CP6/ai_log/`. Expectativas F-31 a F-49 validadas por Rui Carneiro a 05-12-2026, antes da execução. Resultados lidos dos `.results.json` do runner. |

E substituir, na linha "Verificação independente": "Os casos F-31 a F-47 aguardam conferência manual nominal por um elemento do grupo" por "Os casos F-31 a F-49 foram validados por Rui Carneiro a 05-12-2026, antes da execução."

## Anexo a acrescentar (capítulo 13) — Entregáveis CP06

Tabela 55 – Entregáveis CP06

| Ficheiro | Localização | Descrição |
|---|---|---|
| `Relatorio_Final_rascunho.md` | `Trabalho_CP6/` | Rascunho do relatório final (4–6 páginas) |
| `TestResults_T08_CP06_template.xlsx` | `Trabalho_CP6/` | Workbook principal, no template do docente |
| `baseline_humana/` | `Trabalho_CP6/` | Suite humana original congelada (H-01 a H-16) |
| `gap_cases_cp6.json`, `validacao_gap_cases.md` | `Trabalho_CP6/` | Desenho e validação de F-31 a F-49 |
| `RUN-CP6-20261205-183401/` | `Trabalho_CP6/runs/` | Execução oficial do CP06: suites, resultados, controlos de processo, hashes |
| `DEMO.md`, `tools/demo.sh` | `Trabalho_CP6/` | Guião e script da demonstração |
| `CP6_pendentes.md` | `Trabalho_CP6/` | Correções pendentes e verificação de consistência |
| `AI_DISCLOSURE.md` | `Trabalho_CP6/` | Utilização de IA e contribuições (CP01–CP06) |
| `TestResults_T08_CP05.xlsx` | `Trabalho_CP5/entregue/` | Workbook submetido no CP05, preservado |
