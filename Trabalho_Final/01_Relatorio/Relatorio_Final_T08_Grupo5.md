# Contexto e objetivos

Testámos a função `quote(weight, zone, express)` do pacote fornecido T08-B1.0, que devolve um estado (`OK`, `INVALID` ou `UNAVAILABLE`) e uma taxa inteira em euros. A aplicação não é desenvolvimento nosso e não a corrigimos. O trabalho consistiu em desenhar testes, executá-los e relatar o observado, usando as regras BR-01 a BR-08 como oráculo, e em comparar criticamente o desenho humano com os candidatos gerados por IA.

Os objetivos foram avaliar a correção e a cobertura das duas origens de testes, identificar e evidenciar defeitos e explicitar o que ficou por testar.

A abordagem é de caixa-preta, baseada na especificação, com partições de equivalência e análise de valores de fronteira. Ficaram fora do âmbito a interface gráfica, o desempenho, a segurança e a alteração dos ficheiros do docente. Priorizámos os riscos abaixo.

| Risco | Mitigação | Estado final |
|:---|:---|:---|
| Aceitar expectativas da IA sem verificação | Expectativas derivadas das BR antes de executar | 3 expectativas erradas detetadas |
| Ambiente abaixo de Python 3.10 | Repetição em ambiente conforme | Resolvido (3.12.16); execuções em 3.9.6 não contam |
| Interpretação errada das regras | Revisão estática das BR | Sem questões em aberto |
| Perda de independência por leitura do código | Declaração e pontos neutros adicionais | Ocorreu no CP02; ver secção 4 |

As execuções que contam correram em macOS 27.2.1 (arm64) com Python 3.12.16, numa cópia limpa de `app/`. A aplicação do docente ficou inalterada antes e depois de cada execução.

# Abordagem e técnicas de teste

## Revisão estática

Analisámos a clareza e a testabilidade das BR-01 a BR-08 em seis pontos. Todos se resolvem pelo texto das regras.

| Ponto analisado | Regra | Resolução |
|:---|:---|:---|
| `True` como peso (`bool` é subclasse de `int`) | BR-01 | INVALID, a regra exclui booleanos |
| Peso `float`, por exemplo 500.0 | BR-01 | INVALID, exige um inteiro e não há coerção |
| Peso `None` ou texto | BR-01 | INVALID, não é um inteiro |
| `express` igual a 1, 0 ou `"False"` | BR-01 | INVALID, exige um booleano |
| Peso inválido em REMOTE com express | BR-05 | INVALID, a validação precede a disponibilidade |
| 5000 g em REMOTE com express | BR-04 | Disponível, só é indisponível acima de 5000 g |

Os casos do `float` e do `None` foram inicialmente marcados para confirmação e encerrados pela exigência de inteiro sem coerção. Não identificámos ambiguidades genuínas e não inventámos questões para preencher a folha *Static Review*.

## Desenho de testes e oráculo

O modelo divide o peso em tipos inválidos, valores abaixo de 1, três escalões (1–1000, 1001–5000, 5001–20000) e valores acima de 20000; a zona em LOCAL, REMOTE e inválida; o express em booleano e não booleano; e acrescenta a disponibilidade (REMOTE com express até 5000 g ou acima). Há dez fronteiras: 0, 1, 1000, 1001, 5000, 5001, 20000 e 20001, mais 5000 e 5001 em REMOTE com express.

O oráculo segue a ordem da BR-05: validar (BR-01), verificar a disponibilidade (BR-04) e só depois calcular a taxa (base de 5, 8 ou 12 EUR, mais 4 EUR em REMOTE e 6 EUR em express). As expectativas foram calculadas à mão e conferidas com `oracle.py`, que segue apenas as BR e não importa a aplicação.

Os testes estão organizados em três camadas.

| Camada | Casos | Origem |
|:---|:---|:---|
| (a) Suite humana original | H-01 a H-16 | Só a partir das BR, congelada a 30/10/2026, antes de abrir os candidatos |
| (b) Adições após a revisão da IA | F-17 a F-30 | 2 candidatos aceites, 1 revisto e 11 casos do grupo |
| (c) Casos de lacuna | F-31 a F-49 | Fronteiras em REMOTE, valores nulos e pontos interiores |

A suite final (`final_cases.json`) junta as camadas (a) e (b), com 30 casos. A camada (c) foi congelada antes de executar e as expectativas foram validadas por Rui Carneiro a 05/12/2026. O H-ENV serve apenas para verificar o ambiente.

A camada (a), com o resultado esperado fixado antes da execução e o observado no CP05:

| Caso | Entrada (peso, zona, express) | Esperado | Observado | Veredicto |
|:---|:---|:---|:---|:---|
| H-01 | 500, LOCAL, false | OK 5 | OK 5 | PASS |
| H-02 | 1, LOCAL, false | OK 5 | OK 5 | PASS |
| H-03 | 1000, LOCAL, false | OK 5 | OK 8 | FAIL |
| H-04 | 1001, LOCAL, false | OK 8 | OK 8 | PASS |
| H-05 | 5000, LOCAL, false | OK 8 | OK 8 | PASS |
| H-06 | 5001, LOCAL, false | OK 12 | OK 12 | PASS |
| H-07 | 20000, LOCAL, false | OK 12 | INVALID | FAIL |
| H-08 | 0, LOCAL, false | INVALID | INVALID | PASS |
| H-09 | 20001, LOCAL, false | INVALID | INVALID | PASS |
| H-10 | 500, REMOTE, false | OK 9 | OK 4 | FAIL |
| H-11 | 500, LOCAL, true | OK 11 | OK 11 | PASS |
| H-12 | 500, REMOTE, true | OK 15 | OK 10 | FAIL |
| H-13 | 5000, REMOTE, true | OK 18 | OK 10 | FAIL |
| H-14 | 5001, REMOTE, true | UNAVAILABLE | OK 10 | FAIL |
| H-15 | true, LOCAL, false | INVALID | INVALID | PASS |
| H-16 | 500, local, false | INVALID | INVALID | PASS |

Os 12 candidatos foram tratados como afirmações a verificar. Aceitámos dois (AI-11 e AI-12, agora F-17 e F-18), revimos um (AI-09 esperava OK com 22 EUR onde a BR-04 manda UNAVAILABLE, agora F-19) e rejeitámos nove: cinco por duplicarem casos humanos, dois por serem pontos interiores sem valor novo e dois por terem expectativas erradas. As justificações estão na folha *Technique*.

# Principais resultados

## Execução

| Suite | Casos | PASS | FAIL | Execução |
|:---|---:|---:|---:|:---|
| (a) Humana original | 16 | 10 | 6 | CP05 |
| Candidatos IA originais | 12 | 10 | 2 | CP05 |
| Final, camadas (a) e (b) | 30 | 20 | 10 | CP06 |
| (c) Lacunas | 19 | 10 | 9 | CP06 |

Os nove controlos de processo (independência entre chamadas, ausência de efeitos secundários e códigos de saída do runner) passaram. O código de saída 1 é o esperado quando há defeitos.

**Um PASS de um teste gerado por IA não valida o oráculo.** O AI-05 espera 4 EUR para 500 g em REMOTE, quando a regra dá 9 EUR, e o AI-06 espera 8 EUR para 1000 g em LOCAL, quando dá 5 EUR. Ambos passam porque a aplicação devolve exatamente esses valores errados. São defeitos de dados (DATA-01 e DATA-02). O AI-09 falha, mas contra uma expectativa também errada (DATA-03).

## Defeitos confirmados

Todos os FAIL com expectativa correta correspondem a quatro defeitos, descritos pelo sintoma. Cada um foi reproduzido três vezes em processos novos.

| Defeito | Reprodução | Esperado e observado | Severidade e justificação |
|:---|:---|:---|:---|
| DEF-01 (BR-01) | 20000, LOCAL, false | OK 12; INVALID | Alta: recusa o peso máximo válido |
| DEF-02 (BR-02) | 1000, LOCAL, false | OK 5; OK 8 | Média-alta: cobra 3 EUR a mais numa fronteira |
| DEF-03 (BR-03) | 500, REMOTE, false | OK 9; OK 4 | Crítica: cobra a menos as encomendas REMOTE |
| DEF-04 (BR-04) | 5001, REMOTE, true | UNAVAILABLE; OK 10 | Alta: vende um serviço indisponível |

No DEF-03 a taxa não inclui a base: devolve 4 EUR sem express e 10 EUR com express nos escalões testados. No DEF-04 o sintoma aparece a 5001, 6000, 8000 e 10000 g, mas 10001, 12500 e 15000 g devolvem UNAVAILABLE; a 20000 g fica escondido pelo DEF-01. Só testámos pontos isolados e não afirmamos a fronteira exata nem a causa. Os relatórios completos estão na folha *Defects*.

## Rastreabilidade

| Defeito | Testes que o suportam | Evidência |
|:---|:---|:---|
| DEF-01 | H-07, F-40, F-43 | `.results.json` das suites final e de lacunas |
| DEF-02 | H-03 | `.results.json` da suite final |
| DEF-03 | H-10, H-12, H-13, F-18, F-29, F-36 a F-39, F-41, F-42 | idem, final e lacunas |
| DEF-04 | H-14, F-19, F-30, F-46 | idem, final e lacunas |

## Comparação entre o desenho humano e a IA

Comparámos suites de igual dimensão: H-01 a H-12, fixados por ordem de identificador, contra AI-01 a AI-12.

| Critério | Humana H-01 a H-12 | IA AI-01 a AI-12 |
|:---|:---|:---|
| Fronteiras cobertas, em 10 | 8 | 3 |
| Expectativas erradas | 0 | 3 |
| Duplicados exatos internos | 0 | 1 |
| Defeitos detetados com as expectativas originais | DEF-01, 02 e 03 | DEF-03 |
| Defeitos detetados com o oráculo corrigido | DEF-01, 02 e 03 | DEF-02, 03 e 04 |

A suite de IA nunca revelaria o DEF-01, por não testar 20000 g. A suite humana completa (16 casos) cobre as dez fronteiras e deteta os quatro defeitos. Estas conclusões valem só para este conjunto, curado pelo docente com erros propositados, e não medem a capacidade de modelos de IA nem de pessoas.

# Cobertura e limitações

| Requisito | R01 | R02 | R03 | R04 | R05 | R06 | R07 |
|:---|---:|---:|---:|---:|---:|---:|---:|
| Ligações executadas / desenhadas | 24/24 | 25/25 | 17/17 | 12/12 | 7/7 | 5/5 | 5/5 |

São 95 ligações únicas entre requisitos e testes, todas executadas. O R08 (proveniência da IA, oráculo independente e decisões de revisão) não é verificável por teste executável: está evidenciado nas folhas *Technique* e *Static Review* e na declaração de IA. Executar todas as ligações não prova correção; mostra apenas que cada regra foi exercitada.

Há redundância assumida: F-19 e F-30 estão na partição do H-14, e o F-28 repete os dados do AI-03, que rejeitámos.

O risco residual mais grave é o DEF-03, seguido do DEF-04 e do DEF-01. As limitações são as seguintes. Os quatro defeitos continuam abertos. Tipos que o JSON não representa (`float` não finitos, tuplos) não foram testados. A indisponibilidade em REMOTE foi exercitada em pontos isolados. Os controlos de independência usam entradas fixas. As execuções oficiais correram numa única máquina; os 49 casos das suites final e de lacunas foram também corridos por outro membro do grupo, noutra máquina. O grupo leu `shipping.py` no CP02, contra o charter; essa leitura não serviu de oráculo, mas influenciou a escolha do F-46 e do F-47, e por isso acrescentámos os pontos neutros F-48 e F-49.

# Conclusões e lições aprendidas

As regras de negócio permitiram derivar um oráculo independente, e os testes desenhados a partir delas revelaram quatro defeitos reproduzíveis na build T08-B1.0, um deles crítico. Enquanto o DEF-03 não for corrigido, as taxas das encomendas REMOTE não são fiáveis, e os restantes três defeitos afetam fronteiras de preço, de peso e de disponibilidade.

Os candidatos de IA acrescentaram dois casos aceites e um revisto, mas trouxeram três expectativas erradas, duas delas a produzir PASS enganadores. Neste conjunto, a IA foi útil como fonte de propostas e não como oráculo.

Retiramos quatro lições. A expectativa tem de ser fixada antes da execução e a partir das regras. A análise de fronteiras fez a diferença, porque o DEF-01 só aparece a 20000 g. Uma cobertura de 100% das ligações mostra o que foi exercitado e não garante correção. A independência perde-se facilmente, como aconteceu quando lemos o código no CP02. Numa próxima iteração, confirmaríamos o ambiente antes da primeira execução, reproduziríamos os resultados numa segunda máquina com Python 3.10+ e exploraríamos a fronteira do sintoma do DEF-04.

# Contribuições e declaração de IA

| Membro | Função e trabalho registado |
|:---|:---|
| Eduardo Dias (pg61456) | Coordenação; charter; ambiente e reposição da baseline; execuções do CP05 e do CP06; workbook e demonstração |
| Rui Carneiro (pg63791) | Desenho da suite humana, com Eduardo Dias; rastreabilidade do workbook; pacote do CP05; validação de F-31 a F-49 |
| Érica Moreira (pg65641) | Revisão da IA e execução, segundo o charter; supervisão da execução da IA; validação das execuções humanas; fronteira dos 5000 g |
| Beatriz Barbosa (pg63744) | Defeitos e cobertura; validação da execução da IA e de F-17 a F-30; precedência de validação |

**Utilização de IA.** Recorremos a ferramentas de IA como apoio à análise, ao desenho de casos adicionais, aos scripts, à execução dos testes e à redação, com base no pacote do docente e no repositório do grupo, sem dados reais.

**Verificação independente.** Expectativas derivadas das BR, resultados dos `.results.json` do runner e validações com nome. O `ai_candidates.json` é do docente e não foi alterado.

# Anexo A. Reprodução e evidências {.unnumbered}

Na raiz da pasta, com Python 3.10 ou superior, `bash reproduzir.sh` copia a aplicação para uma pasta temporária e executa as quatro suites. Os totais devem ser os da secção 3.

| Conteúdo | Localização |
|:---|:---|
| Workbook no modelo do docente (59 casos, 234 execuções) | `02_Workbook/` |
| Charter, suites, revisão dos candidatos, validação e oráculo | `03_Charter_e_Desenho/` |
| Execuções CP05 e CP06 e relatórios de defeito | `04_Execucao_e_Defeitos/` |
| Ligações requisito–teste | `05_Cobertura_e_Limitacoes/` |
| Contribuições e utilização de IA | `06_Contribuicoes_e_IA/` |
| Diapositivos e guião de demonstração | `07_Apresentacao/` |
