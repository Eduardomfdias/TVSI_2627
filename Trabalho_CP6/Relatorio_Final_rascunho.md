# T08 — Desenho de Testes com Assistência de IA · Relatório Final (rascunho CP06)

**Universidade do Minho — Tecnologias e Verificação de Sistemas de Informação 2026/27**
**Build T08-B1.0 · Grupo 5**
Eduardo Dias (pg61456) · Rui Carneiro (pg63791) · Érica Moreira (pg65641) · Beatriz Barbosa (pg63744)
Rascunho para feedback de 9 de dezembro de 2026 · versão final prevista para 15 de dezembro de 2026

<!-- INÍCIO DO CORPO (contagem de palavras) -->

## 1. Âmbito, riscos e abordagem

Testámos a função `quote(weight, zone, express)` do pacote T08-B1.0. A função devolve um estado (`OK`, `INVALID` ou `UNAVAILABLE`) e uma taxa em euros. Não desenvolvemos nem corrigimos a aplicação: o nosso trabalho é desenhar testes, executá-los e relatar o que observamos, usando as regras BR-01 a BR-08 como único oráculo.

No charter, o Eduardo Dias ficou com a coordenação e o ambiente, o Rui Carneiro com o desenho, a Érica Moreira com a revisão da IA e a execução, e a Beatriz Barbosa com os defeitos e a cobertura. Identificámos três riscos principais: aceitar as expectativas da IA sem verificação, trabalhar num ambiente fora da norma e interpretar mal as regras. Mitigámo-los assim: as expectativas foram sempre derivadas das BR antes de executar; as execuções em Python 3.9.6 foram mantidas como histórico, mas não contam; a revisão estática tratou as ambiguidades.

As execuções que contam correram em macOS 27.2.1 com Python 3.12.16, numa cópia limpa da pasta `app/`. O `shipping.py` e o `run_cases.py` têm o mesmo SHA-256 antes e depois de cada run. Os registos completos (build, sistema, Python, data, tester, output e evidência) estão na folha Executions do workbook.

## 2. Revisão estática

Registámos quatro questões. Pode `True` ser aceite como peso? Pode `1` ou `"False"` contar como booleano? O peso 5000 g ainda tem express em REMOTE? Um peso inválido com REMOTE e express dá INVALID ou UNAVAILABLE? O texto das regras resolve as quatro. A BR-01 diz "excluding booleans", "an actual boolean" e "no trimming/coercion". A BR-04 diz "At exactly 5000 it is available". A BR-05 dá precedência à validação sobre a disponibilidade. Não ficou nenhuma questão em aberto: para qualquer entrada conseguimos derivar o resultado esperado sem olhar para a aplicação. O registo está na folha Static Review.

## 3. Desenho e oráculo

O modelo de partições divide o peso em tipos inválidos, valores abaixo de 1, os três escalões (1–1000, 1001–5000, 5001–20000) e valores acima de 20000. Divide a zona em LOCAL, REMOTE e inválida, e o express em booleano ou não booleano. Acrescenta a partição de disponibilidade (REMOTE com express até 5000 g ou acima). Daqui resultam dez fronteiras: 0, 1, 1000, 1001, 5000, 5001, 20000 e 20001, e 5000 e 5001 em REMOTE com express.

Os testes estão organizados em três camadas, que mantemos sempre separadas:

- **(a) Suite humana original, H-01 a H-16.** Foi desenhada só a partir das BR e congelada em `Trabalho_CP2/human_cases.json` no commit `54ec4d3` (30/10/2026), antes de abrirmos os candidatos de IA (commit `5f9567e`, 8/11). Não foi alterada desde então. Há uma cópia de referência em `Trabalho_CP6/baseline_humana/`. O H-ENV é só a verificação de ambiente e não faz parte desta suite.
- **(b) Adições depois da revisão da IA, F-17 a F-30.** Incluem os dois candidatos aceites, o candidato revisto e onze casos do grupo para tipos inválidos e precedência.
- **(c) Casos de lacuna, F-31 a F-49.** Desenhados no CP05 e no CP06 para fronteiras de peso em REMOTE, valores null e pontos interiores da indisponibilidade. As expectativas foram validadas pelo Rui Carneiro a 5/12, com o desenho já congelado em Git e antes da execução.

As expectativas foram calculadas à mão, por exemplo 500 g em REMOTE com express dá 5 € + 4 € + 6 € = 15 €. Depois conferimo-las com um oráculo em Python (`oracle.py`) que segue apenas as BR e não importa a aplicação.

Revimos os 12 candidatos de IA como afirmações a verificar e não como oráculo. Aceitámos dois: o AI-11, que passou a F-17, e o AI-12, que passou a F-18. Revimos um: o AI-09 esperava OK com fee 22 para 6000 g em REMOTE com express, mas a BR-04 manda UNAVAILABLE, e o caso passou a F-19. Rejeitámos nove. Cinco são duplicados de casos humanos (o AI-10 é também duplicado do AI-01), dois são pontos interiores sem valor novo e dois têm expectativas erradas. As justificações caso a caso estão na folha Technique.

**Um PASS de um teste da IA não valida o oráculo.** O AI-05 espera fee 4 para 500 g em REMOTE, quando a regra dá 5 € + 4 € = 9 €. O AI-06 espera fee 8 para 1000 g em LOCAL, quando a regra dá 5 €. Os dois passam no runner, porque a aplicação devolve exatamente esses valores errados. O PASS confirma apenas que a expectativa coincide com o output, e não que a expectativa está certa. Registámo-los como defeitos de dados, DATA-01 e DATA-02. O AI-09 falha no runner, mas falha contra uma expectativa errada (DATA-03), por isso esse FAIL também não prova nada sozinho.

## 4. Execuções e findings

A suite (a) deu 10 PASS e 6 FAIL. Os 12 candidatos de IA originais deram 10 PASS e 2 FAIL (os dois no RUN-CP5-20261122-212810). A suite final, que junta (a) e (b) em 30 casos, deu 20 PASS e 10 FAIL. A camada (c), com 19 casos, deu 10 PASS e 9 FAIL. Estas duas últimas correram no RUN-CP6-20261205-183401 (Eduardo Dias, Python 3.12.16) e foram repetidas individualmente por Rui Carneiro em 09-12-2026 no RUN-CP6-RUI-20261209-095500 (macOS 26.7.3, Python 3.9.6 — abaixo de BR-06 3.10+, com 0 divergências nos 49 casos). A suite final repetiu o resultado do CP05 caso a caso. Os nove controlos de processo (independência das chamadas e exit code 2 do runner) passaram em 3.12, tal como tinham passado em 3.9.6. O detalhe está na folha Executions e no `RUN_SUMMARY.md` de cada run.

Todos os FAIL com expectativa correta correspondem a quatro defeitos, descritos apenas pelo sintoma:

- **DEF-01 (alta):** 20000 g, o peso máximo válido, é devolvido como INVALID (H-07, F-40, F-43).
- **DEF-02 (média-alta):** 1000 g é cobrado a 8 € em vez de 5 € (H-03).
- **DEF-03 (crítica):** em REMOTE a fee não inclui a base, e dá 4 € sem express ou 10 € com express, qualquer que seja o peso. Exemplo: 500 g devia custar 9 € e custa 4 €. Suportado por H-10, H-12, H-13, F-18, F-29, AI-12, F-36 a F-39, F-41 e F-42.
- **DEF-04 (alta):** REMOTE com express acima de 5000 g devolve OK com fee 10 em vez de UNAVAILABLE (H-14, F-19, F-30, F-46). Os pontos neutros do CP06 (12500 e 15000 g), tal como 10001 g, devolvem UNAVAILABLE. A 20000 g o sintoma fica escondido pelo DEF-01. Testámos pontos isolados e não determinamos a fronteira exata do sintoma.

Cada defeito foi reproduzido três vezes em processos novos, sempre com o mesmo resultado. Vários FAIL apoiam o mesmo defeito e não os contamos duas vezes. A camada (c) não revelou sintomas novos, por isso não há DEF-05. Também há redundância: F-19 e F-30 estão na partição de H-14, e F-28 repete os inputs do AI-03, que tinha sido rejeitado. Os relatórios completos estão na folha Defects.

## 5. Comparação entre a suite humana e a suite de IA

Na comparação T6 (igual dimensão), comparámos o subconjunto H-01 a H-12 da suite humana original (fixado por ordem de ID antes do cálculo) com os 12 candidatos de IA (AI-01 a AI-12). Esta comparação incide apenas sobre esse subconjunto de 12 casos humanos, e não sobre a suite humana completa (H-01 a H-16). O subconjunto H-01 a H-12 cobre 8 das 10 fronteiras, sem expectativas erradas nem duplicados, e deteta DEF-01, DEF-02 e DEF-03. O conjunto de 12 candidatos de IA cobre 3 fronteiras, tem três expectativas erradas e um duplicado interno (AI-10 igual a AI-01; a sobreposição com casos humanos foi motivo de rejeição e não entra nesta contagem). Com as expectativas originais, a IA deteta apenas DEF-03; com expectativas corrigidas mostraria DEF-02, DEF-03 e DEF-04, mas nunca DEF-01 (nenhum candidato testa 20000 g). A suite humana completa — camada (a), 16 casos (H-01 a H-16) — cobre as 10 fronteiras e deteta os quatro defeitos.

Estas conclusões valem só para este conjunto de 12 candidatos. O conjunto foi preparado pelo docente com erros propositados (AI_PROVENANCE) e não mede a capacidade de nenhum modelo de IA. Não tiramos conclusões gerais sobre a IA nem sobre os humanos. A lição que fica é a do ponto 3: uma expectativa errada que coincide com o defeito produz um PASS enganador, e só um oráculo derivado das regras o apanha.

## 6. Cobertura, lacunas, riscos residuais e limitações

Distinguimos cobertura por testes, evidência documental, requisitos não aplicáveis e lacunas por resolver. Na folha `Coverage` existem 95 ligações únicas entre requisitos e testes para R01–R07, todas executadas: R01 (24/24), R02 (25/25), R03 (17/17), R04 (12/12), R05 (7/7), R06 (5/5) e R07 (5/5). O R08 (BR-08), sobre proveniência da IA, oráculo independente e decisões de revisão, tem 0/0 ligações na matriz — valor que não significa cobertura de 100% por testes. Pela sua natureza procedimental, R08 não é aplicável à matriz de testes executáveis e é satisfeito por evidência documental (`Technique`, `AI_PROVENANCE.md`, `AI_DISCLOSURE.md` e `t6_comparacao.md`). Executar todas as 95 ligações de R01–R07 não prova correção; mostra apenas que cada regra foi exercitada.

Ficam lacunas por resolver: tipos fora do JSON não foram testados, a partição REMOTE com express acima de 5000 g tem apenas sete pontos isolados (sem fronteira exata do sintoma) e os controlos de independência usam entradas fixas. Como limitações de processo, o grupo leu a aplicação no CP02 contra o charter (influenciando F-46/F-47, pelo que acrescentámos os pontos neutros F-48/F-49), e as execuções em Python 3.10+ (BR-06) correram numa só máquina, mantendo-se pendente a reprodução cruzada em 3.10+.

O risco residual mais sério é o DEF-03, que afeta todas as encomendas REMOTE. Seguem-se o DEF-04 e o DEF-01.

## 7. Contribuições individuais e declaração de IA

O estado das contribuições distingue trabalho realizado, revisto, validado e pendente (detalhe em `AI_DISCLOSURE.md`):

- **Eduardo Dias (pg61456):** realizou a coordenação, charter, reposição da baseline e operação dos runs CP05/CP06 (incluindo P-BR05/P-ROB em 3.12.16); reviu BR-05 e validou resultados do RUN-CP5; mantém pendentes a revisão pós-9/12, o DOCX e o ZIP final.
- **Rui Carneiro (pg63791):** realizou o desenho da suite humana (com Eduardo Dias), a rastreabilidade do workbook, o pacote CP05 e a execução individual dos 49 casos no `RUN-CP6-RUI-20261209-095500` (09-12-2026); validou nominalmente F-31 a F-49 (05-12-2026); coordena a consolidação da confirmação escrita de cada membro (pendente).
- **Érica Moreira (pg65641):** realizou a REV-03 e consta nos registos na supervisão de `RUN-AI` e validação das execuções humanas (`H-01..H-16` no CP04 e `RUN-CP5`); mantém pendentes a reprodução cruzada e a confirmação nominal das suas responsabilidades.
- **Beatriz Barbosa (pg63744):** realizou a caracterização de defeitos e a REV-04, constando na validação de `RUN-AI`, `F-17..F-30` (CP04) e `RUN-CP5`; mantém pendentes a confirmação visual opcional no Excel e a confirmação nominal das suas responsabilidades.

Usámos o Claude (CP01) e o Claude Code (CP02 a CP06, com os modelos Sonnet 4.6 e Opus 5.5) para sistematizar partições, escrever scripts de apoio (oráculo, workbook, controlos), preparar execuções e redigir rascunhos. O material entregue à IA foi o pacote do docente e o nosso repositório, sem dados reais. A verificação foi independente: as expectativas vêm das BR e foram conferidas por um membro do grupo, os resultados vêm dos `.results.json` do runner, e as validações têm nome e data. O registo completo está em `AI_DISCLOSURE.md`. O `ai_candidates.json` é material do docente e foi tratado como objeto de revisão.

<!-- FIM DO CORPO -->

---

## Anexo A — Inventário de evidências

| Evidência | Localização |
|---|---|
| Suite humana original congelada (camada a) | `Trabalho_CP6/baseline_humana/` (cópia de `Trabalho_CP2/human_cases.json`, commit `54ec4d3`) |
| Charter | `Trabalho_CP1/CP1.md` |
| Workbook principal (template do docente alargado e preenchido) | `Trabalho_CP6/TestResults_T08_CP06_template.xlsx` |
| Workbook detalhado de apoio (11 colunas em Executions) | `Trabalho_CP6/TestResults_T08_CP06.xlsx` · CSV em `Trabalho_CP6/csv_import/layout_professor/` |
| Execução CP05 (humana, IA, final) | `Trabalho_CP5/runs/RUN-CP5-20261122-212810/` (inclui `t6_comparacao.md` e `reproducoes_isoladas.txt`) |
| Desenho e validação F-31..F-49 | `Trabalho_CP6/gap_cases_cp6*.json` · `validacao_gap_cases.md` · `evidence/sha256_desenho_congelado.txt` |
| Execuções CP06 | `Trabalho_CP6/runs/RUN-CP6-20261205-183401/` (Eduardo Dias, Py 3.12.16) · `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/` (Rui Carneiro, Py 3.9.6) |
| Cobertura e consistência | `Trabalho_CP6/evidence/coverage_valores_esperados.txt` · `evidence/verificacao_consistencia.txt` |
| Oráculo | `Trabalho_CP5/tools/oracle.py` |
| Declaração de IA | `Trabalho_CP6/AI_DISCLOSURE.md` · `Trabalho_CP6/ai_log/` |

## Anexo B — Correções a checkpoints anteriores

- **CP02/CP03:** algumas respostas da revisão estática citavam a aplicação. Foram reescritas só com o texto das BR (CP05 e CP06).
- **CP03/CP04:** o template do docente e o `AI_PROVENANCE` foram alterados por engano e repostos a 22/11 (`Trabalho_CP5/evidence/baseline_restauro_20261122/`).
- **CP04:** houve execuções em Python 3.9.6. Ficaram no histórico como não conformes e foram repetidas em 3.12.16.
- **CP05:** o plano tinha como P0 "corrigir `shipping.py`" e como P1 "100% PASS". As duas prioridades foram retiradas, porque o objeto de teste tem de ficar inalterado (`CP6_pendentes.md` §2).

## Anexo C — Histórico CP01–CP05

| Checkpoint | Trabalho | Resultado |
|---|---|---|
| CP01 | Charter, papéis, ambiente, revisão estática inicial | H-ENV PASS (3.9.6, não conforme) |
| CP02 | Partições, fronteiras, suite humana H-01..H-16 congelada | 10 PASS / 6 FAIL |
| CP03 | Revisão dos 12 candidatos IA (2/1/9); suite final de 21 casos | 3 expectativas IA erradas |
| CP04 | Suite final de 30 casos; workbook; defeitos | Final 20/10 |
| CP05 | Reexecução em 3.12.16; defeitos só por sintoma; cobertura; T6; desenho F-31..F-47 | Resultados iguais aos do CP04 |
