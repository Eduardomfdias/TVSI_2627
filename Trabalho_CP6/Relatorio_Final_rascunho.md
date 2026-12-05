# T08 — Desenho de Testes com Assistência de IA · Relatório Final (rascunho CP06)

**Universidade do Minho — Tecnologias e Verificação de Sistemas de Informação 2026/27**
**Build T08-B1.0 · Grupo 5**
Eduardo Dias (pg61456) · Rui Carneiro (pg63791) · Érica Moreira (pg65641) · Beatriz Barbosa (pg63744)
Rascunho para feedback de 9 de dezembro de 2026 · versão final prevista para 15 de dezembro de 2026

<!-- INÍCIO DO CORPO (contagem de palavras) -->

## 1. Âmbito, riscos e abordagem

Este trabalho testa a função `quote(weight, zone, express)` do ficheiro `shipping.py`, fornecida pelo docente no pacote T08-B1.0. A função devolve um estado (`OK`, `INVALID` ou `UNAVAILABLE`) e uma taxa em euros. Não desenvolvemos a aplicação nem a corrigimos. O nosso papel é desenhar testes, executá-los e relatar o que encontramos, usando as regras de negócio BR-01 a BR-08 como único oráculo.

O charter do CP01 definiu quatro papéis. O Eduardo Dias coordena e prepara o ambiente, o Rui Carneiro desenha os testes, a Érica Moreira revê o material de IA e executa, e a Beatriz Barbosa trata dos defeitos e da cobertura. O âmbito inclui a revisão estática, o desenho humano independente, a revisão crítica dos 12 candidatos de IA, a execução das suites com o runner fornecido e a comparação entre desenho humano e desenho de IA. Ficaram fora do âmbito a interface gráfica, o desempenho e a inspeção do código-fonte.

Os riscos principais eram três. O primeiro era tomar as expectativas da IA como verdade. Mitigámo-lo derivando todas as expectativas das BR antes de qualquer execução. O segundo era usar um ambiente fora da norma: a máquina inicial tinha Python 3.9.6 e a BR-06 exige 3.10 ou superior. As execuções em 3.9.6 foram preservadas, mas marcadas como não conformes, e todas as execuções que contam foram feitas em Python 3.12.16. O terceiro era a ambiguidade das regras, tratada na revisão estática.

As execuções oficiais correram em macOS 27.2.1 (arm64) com Python 3.12.16, sempre numa cópia limpa da pasta `app/` e com o comando `python3.12 -E -s run_cases.py <suite>.json`. Os ficheiros `shipping.py` e `run_cases.py` têm o mesmo SHA-256 antes e depois de cada execução e coincidem com o pacote original. As execuções do CP06 estão no run `RUN-CP6-20261205-183401`.

## 2. Revisão estática

Revimos as oito regras à procura de ambiguidades reais. Registámos quatro questões. A REV-01 perguntava se `True` e `False` deviam ser rejeitados como peso, já que em Python `bool` é um subtipo de `int`. A REV-02 perguntava se valores como `1` ou `"False"` podiam contar como booleanos no campo `express`. A REV-03 perguntava se 5000 g ainda tem express disponível em REMOTE. A REV-04 perguntava o que acontece a um peso inválido com REMOTE e express: INVALID ou UNAVAILABLE?

Na primeira versão, algumas respostas citavam o comportamento da implementação. Isso foi um erro de método, corrigido no CP05. Todas as questões se resolvem com o texto das regras. A BR-01 diz "excluding booleans", "an actual boolean" e "no trimming/coercion", o que fecha a REV-01 e a REV-02. A BR-04 diz "At exactly 5000 it is available", o que fecha a REV-03. A BR-05 diz que a validação tem precedência sobre a disponibilidade, o que fecha a REV-04. Concluímos que não há questões de especificação em aberto: para qualquer entrada é possível derivar o resultado esperado sem olhar para o código.

## 3. Desenho e oráculo

O desenho parte de um modelo de partições. O peso divide-se em tipos inválidos (booleano, null, string, decimal), valores abaixo de 1, os três escalões (1–1000, 1001–5000, 5001–20000) e valores acima de 20000. A zona pode ser LOCAL, REMOTE ou inválida. O express pode ser verdadeiro, falso ou um valor não booleano. Há ainda a partição de disponibilidade: REMOTE com express até 5000 g ou acima de 5000 g. Daqui saem dez fronteiras: os pesos 0, 1, 1000, 1001, 5000, 5001, 20000 e 20001, e os pontos 5000 e 5001 em REMOTE com express.

A suite humana foi desenhada e congelada no CP02, antes de abrirmos o ficheiro `ai_candidates.json`. Tem 16 casos (H-01 a H-16), mais o caso de ambiente H-ENV, e cobre as dez fronteiras. As expectativas foram calculadas à mão a partir das regras. Por exemplo, H-12 (500 g, REMOTE, express) espera 5 € + 4 € + 6 € = 15 €. Mais tarde formalizámos estas contas num oráculo em Python (`oracle.py`) que segue apenas as BR e não importa `shipping.py`. Todas as expectativas humanas e finais coincidem com ele.

Depois revimos os 12 candidatos de IA, tratando cada expectativa como uma afirmação a verificar. Aceitámos dois. O AI-11 cobre LOCAL com express no terceiro escalão (12 + 6 = 18) e passou a F-17. O AI-12 cobre REMOTE sem express no segundo escalão (8 + 4 = 12) e passou a F-18. Revimos um: o AI-09 esperava OK com fee 22 para 6000 g em REMOTE com express, o que ignora a BR-04. Corrigimos para UNAVAILABLE e o caso passou a F-19. Rejeitámos nove. Cinco eram duplicados de casos humanos (AI-01, AI-04, AI-07, AI-08 e AI-10, este último também duplicado exato de AI-01), dois eram pontos interiores sem valor novo (AI-02 e AI-03) e dois tinham expectativas erradas (AI-05 e AI-06). O AI-05 espera fee 4 para 500 g em REMOTE, quando a regra dá 5 + 4 = 9. O AI-06 espera fee 8 para 1000 g em LOCAL, quando 1000 g ainda está no primeiro escalão, que custa 5 €. Estes dois erros têm uma consequência importante: os casos passam no runner, porque a aplicação devolve exatamente esses valores errados. São falsos PASS, e foram registados como defeitos de dados (DATA-01 e DATA-02). O AI-09 falha no runner, mas pela razão errada (DATA-03).

A suite final tem 30 casos: os 16 humanos, os três candidatos aceites ou revistos e onze casos novos do grupo (F-20 a F-30) para tipos inválidos, precedência e combinações em falta. No CP05 e no CP06 desenhámos ainda 19 casos de lacuna (F-31 a F-49). Cobrem valores null e string vazia, todas as fronteiras de peso em REMOTE com e sem express, a precedência e pontos interiores da indisponibilidade. Os casos F-48 (12500 g) e F-49 (15000 g) foram acrescentados no CP06 como pontos neutros, escolhidos só a partir da BR-04. As expectativas destes 19 casos foram validadas pelo Rui Carneiro a 5 de dezembro, antes da execução e com o desenho já congelado em Git.

## 4. Execuções e findings

| Suite | Run | Casos | PASS | FAIL | BLOCKED | Exit |
|---|---|---:|---:|---:|---:|---:|
| Humana (H-ENV, H-01..H-16) | RUN-CP5-20261122-212810 | 17 | 11 | 6 | 0 | 1 |
| IA original (AI-01..AI-12) | RUN-CP5-20261122-212810 | 12 | 10 | 2 | 0 | 1 |
| Final (H-01..H-16, F-17..F-30) | RUN-CP6-20261205-183401 | 30 | 20 | 10 | 0 | 1 |
| Lacunas (F-31..F-49) | RUN-CP6-20261205-183401 | 19 | 10 | 9 | 0 | 1 |
| Controlos P-BR05-01..04 e P-ROB-01..05 | RUN-CP6-20261205-183401 | 9 | 9 | 0 | 0 | — |

A suite final deu no CP06 exatamente os mesmos resultados do CP05, caso a caso. Os 19 FAIL das suites final e de lacunas explicam-se todos por quatro defeitos da aplicação. Classificámo-los apenas pelo sintoma observado, sem atribuir causas no código.

O **DEF-01** (severidade alta) faz com que 20000 g, o peso máximo válido, seja devolvido como INVALID. Aparece em H-07, F-40 e F-43. Encomendas válidas no limite são recusadas.

O **DEF-02** (média-alta) cobra 8 € em vez de 5 € a 1000 g, o último peso do primeiro escalão. Aparece em H-03 e seria detetado pelo AI-06 se a expectativa estivesse correta.

O **DEF-03** (crítica) é o mais visível. Em REMOTE, a fee devolvida não inclui a base: dá 4 € sem express e 10 € com express, qualquer que seja o peso. Por exemplo, 500 g em REMOTE devia custar 5 € + 4 € = 9 € e custa 4 €. Afeta todas as encomendas REMOTE com estado OK e é suportado por H-10, H-12, H-13, F-18, F-29, AI-12 e pelos novos F-36 a F-39, F-41 e F-42.

O **DEF-04** (alta) aceita REMOTE com express acima de 5000 g e devolve OK com fee 10, em vez de UNAVAILABLE. Aparece em H-14 (5001 g), F-19 (6000 g), F-30 (8000 g) e F-46 (10000 g). Os pontos neutros do CP06 ajudaram a delimitar o sintoma: em 10001, 12500 e 15000 g a aplicação devolve UNAVAILABLE, como manda a regra. A 20000 g, o DEF-01 esconde o DEF-04. Testámos apenas pontos isolados, por isso não afirmamos onde está exatamente a fronteira do sintoma.

Cada defeito foi reproduzido três vezes, em processos novos, sempre com o mesmo resultado. Nenhum dos FAIL dos casos de lacuna mostrou um sintoma novo, por isso não abrimos um DEF-05. Para não contar o mesmo problema duas vezes, vários FAIL apoiam o mesmo defeito: por exemplo, os seis FAIL REMOTE dos casos de lacuna são todos DEF-03.

Os controlos de processo reexecutados em 3.12 deram o mesmo veredicto que em 3.9.6. Mostram chamadas repetíveis, sem estado residual e sem efeitos laterais (BR-05). Mostram também que o runner devolve exit code 2 quando não recebe argumentos, quando o ficheiro não existe, quando o JSON está malformado, quando há IDs duplicados e quando a raiz não é uma lista (BR-06 e BR-07).

Encontrámos ainda redundância na própria suite final. F-19 e F-30 estão na mesma partição que H-14 e não acrescentam deteção. F-28 tem os mesmos inputs que o AI-03, que tinha sido rejeitado. Mantivemo-los por razões de histórico e assinalámo-los no workbook.

## 5. Comparação entre a suite humana e a suite de IA

Para comparar suites do mesmo tamanho, fixámos antes do cálculo os primeiros 12 casos humanos (H-01 a H-12, por ordem de ID) e comparámo-los com os 12 candidatos de IA. Os 12 casos humanos cobrem R01 a R04, 8 das 10 fronteiras, não têm expectativas erradas nem duplicados, e detetam DEF-01, DEF-02 e DEF-03. Os 12 candidatos de IA cobrem também R05 com um caso, mas só 3 fronteiras. Têm 3 expectativas erradas e um duplicado exato. Com as expectativas originais, detetam apenas o DEF-03, através do AI-12. Com as expectativas corrigidas pelo nosso oráculo, os mesmos inputs mostrariam DEF-02, DEF-03 e DEF-04, mas nunca DEF-01, porque nenhum candidato testa 20000 g.

A suite humana de 12 não deteta o DEF-04 apenas porque o caso que o encontra, H-14, ficou na posição 14. A suite humana completa de 16 deteta os quatro defeitos. A lição que tiramos é limitada a este material. O conjunto de IA foi preparado pelo docente com erros propositados (AI_PROVENANCE), por isso não mede a capacidade de nenhum modelo real. O que mostra é que uma expectativa errada que coincide com o defeito produz um PASS enganador, e que só um oráculo derivado das regras o apanha. Não tiramos daqui conclusões gerais sobre humanos ou sobre IA.

## 6. Cobertura, lacunas, riscos residuais e limitações

No workbook há 95 ligações únicas entre requisitos e testes, e todas têm pelo menos uma execução PASS ou FAIL: R01 tem 24, R02 tem 25, R03 tem 17, R04 tem 12, R05 tem 7, R06 tem 5, R07 tem 5 e R08 não tem nenhuma. O R08 diz respeito à revisão do material de IA e é demonstrado na folha Technique e na declaração de IA, não por chamadas a `quote()`. Cobertura total de ligações não quer dizer que a aplicação esteja correta. Quer dizer apenas que cada regra funcional foi exercitada por pelo menos um caso executado.

Há lacunas que ficam por fechar. Não testámos tipos que o JSON não consegue representar, como tuplos ou valores não finitos, porque o runner só lê JSON. Na partição acima de 5000 g em REMOTE com express testámos sete pontos (5001, 6000, 8000, 10000, 10001, 12500 e 15000) e não todo o intervalo. Os controlos BR-05 usam entradas fixas e não provam a ausência de efeitos laterais em geral.

Há também limitações de processo que queremos declarar. No CP02 o grupo leu o `shipping.py`, o que contraria o âmbito black-box do charter. Essa leitura influenciou a escolha de 10000 e 10001 em F-46 e F-47. Por isso mantemos esses casos como caracterização e acrescentámos os pontos neutros F-48 e F-49. Todas as execuções conformes correram numa só máquina macOS. A reprodução cruzada noutra máquina está planeada antes da entrega final. Por fim, as primeiras execuções foram feitas em Python 3.9.6 e continuam no histórico, mas não entram nos resultados.

O risco residual mais sério é o DEF-03, porque afeta todas as encomendas REMOTE. Seguem-se o DEF-04, que vende um serviço que as regras declaram indisponível, e o DEF-01, que recusa encomendas válidas.

## 7. Contribuições individuais e declaração de IA

O **Eduardo Dias** coordenou o grupo, escreveu o charter, repôs a baseline do docente no CP05 e operou as execuções do CP06 na sua máquina. O **Rui Carneiro** desenhou a suite humana com o Eduardo Dias, reconstruiu a rastreabilidade do workbook no CP05 e validou as expectativas dos casos F-31 a F-49 a 5 de dezembro. A **Érica Moreira** fez a revisão estática da REV-03, validou as execuções da suite humana e tem a seu cargo a reprodução cruzada noutra máquina. A **Beatriz Barbosa** caracterizou os defeitos da aplicação e os defeitos de dados, fez a REV-04 e vai fechar o workbook. *(Secção a rever por cada membro antes de 15/12.)*

Usámos IA como ferramenta de apoio e registámos esse uso em `AI_DISCLOSURE.md`. No CP01 usámos o Claude na estrutura do charter. Do CP02 ao CP06 usámos o Claude Code (os modelos registados foram Sonnet 4.6 e Opus 5.5) para sistematizar partições, escrever scripts de apoio (oráculo, construção do workbook, controlos de processo), preparar a execução e redigir rascunhos de documentos. O material entregue à IA foi o pacote do docente e o repositório do grupo. Não usámos dados reais. A verificação foi independente: todas as expectativas foram derivadas das BR e conferidas por um membro do grupo, os resultados vêm dos ficheiros `.results.json` do runner e não de texto gerado, e as validações humanas têm nome e data. O conjunto `ai_candidates.json` é material do docente e foi tratado como objeto de revisão, não como trabalho nosso.

<!-- FIM DO CORPO -->

---

## Anexo A — Inventário de evidências

| Evidência | Localização |
|---|---|
| Baseline do docente (SHA-256) | `TVSI_T08_Students_B1.0/` · `Trabalho_CP5/evidence/baseline_restauro_20261122/` |
| Charter e revisão estática inicial | `Trabalho_CP1/CP1.md` |
| Suite humana congelada | `Trabalho_CP2/human_cases.json` |
| Classificação dos candidatos IA | workbook, folha Technique · `Trabalho_CP3/Relatorio_CP3.md` |
| Execução oficial CP05 (humana, IA, final) | `Trabalho_CP5/runs/RUN-CP5-20261122-212810/` |
| Comparação T6 | `Trabalho_CP5/runs/RUN-CP5-20261122-212810/t6_comparacao.md` |
| Reproduções isoladas DEF-01..04 | `Trabalho_CP5/runs/RUN-CP5-20261122-212810/reproducoes_isoladas.txt` |
| Desenho e validação F-31..F-49 | `Trabalho_CP6/gap_cases_cp6*.json` · `Trabalho_CP6/validacao_gap_cases.md` · `Trabalho_CP6/evidence/sha256_desenho_congelado.txt` |
| Execução oficial CP06 | `Trabalho_CP6/runs/RUN-CP6-20261205-183401/` (RUN_SUMMARY, results, process, comparacao_cp5, classificacao_fails_gap) |
| Workbook | `Trabalho_CP6/TestResults_T08_CP06.xlsx` · `Trabalho_CP6/csv_import/` |
| Cobertura (valores esperados) | `Trabalho_CP6/evidence/coverage_valores_esperados.txt` |
| Oráculo | `Trabalho_CP5/tools/oracle.py` |
| Declaração de IA | `Trabalho_CP6/AI_DISCLOSURE.md` · `Trabalho_CP6/ai_log/` |

## Anexo B — Resultados completos do RUN-CP6

Ver `Trabalho_CP6/runs/RUN-CP6-20261205-183401/RUN_SUMMARY.md` e `classificacao_fails_gap.txt`. A tabela caso a caso dos 58 registos está na folha Executions do workbook (linhas `RUN-CP6-20261205-183401/...`).

## Anexo C — Histórico CP01–CP05

| Checkpoint | Trabalho | Resultado |
|---|---|---|
| CP01 | Charter, papéis, ambiente (H-ENV), revisão estática inicial | H-ENV PASS (em 3.9.6, não conforme) |
| CP02 | Partições e fronteiras; 16 casos humanos congelados | 10 PASS / 6 FAIL; quatro defeitos observados |
| CP03 | Classificação dos 12 candidatos IA (2 aceites, 1 revisto, 9 rejeitados); suite final de 21 casos | 3 expectativas IA erradas (AI-05, AI-06, AI-09) |
| CP04 | Suite final alargada a 30 casos; workbook e defeitos | Final 20/10; humana 11/6; IA 10/2 |
| CP05 | Reposição da baseline; reexecução em 3.12.16; defeitos black-box; cobertura limpa; T6; desenho F-31..F-47 | Resultados iguais aos do CP04; F-31..F-47 por executar |
| CP06 | F-48/F-49; validação humana; execução F-31..F-49; controlos em 3.12; workbook; este rascunho | Ver secção 4 |
