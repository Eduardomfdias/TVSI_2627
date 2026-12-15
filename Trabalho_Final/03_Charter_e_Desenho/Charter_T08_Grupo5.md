**TVSI 2026/27 · T08 Desenho de Testes com Assistência de IA · Grupo 5 · Build T08-B1.0**
Versão consolidada, numa página, do charter de 22/10/2026.

## Grupo e funções

| Membro | Função | Responsabilidade |
|:---|:---|:---|
| Eduardo Dias (pg61456) | Coordenador e Test Lead | Charter, ambiente, revisão estática, relatório |
| Rui Carneiro (pg63791) | Desenhador de testes | Suite humana, partições e fronteiras |
| Érica Moreira (pg65641) | Revisão de IA e execução | Candidatos de IA, execução e evidências |
| Beatriz Barbosa (pg63744) | Defeitos e cobertura | Defeitos, cobertura e risco residual |

## Âmbito

Comparação crítica entre o desenho humano e o assistido por IA para a função `quote(weight, zone, express)`. Inclui revisão estática das BR-01 a BR-08, suite humana congelada (mínimo 12 casos), classificação dos candidatos de IA, execução das suites, registo de defeitos e cobertura R01 a R08. Exclui inspeção do código, interface gráfica, desempenho, carga e alteração dos ficheiros fornecidos.

## Riscos

| Risco | Mitigação |
|:---|:---|
| Expectativas de IA erradas geram falsa confiança | Oráculo derivado das BR antes de rever a IA |
| Python 3.9.6 instalado, requisito 3.10+ | Registar a versão e repetir em ambiente conforme |
| Regras com fronteiras ambíguas | Revisão estática antes do desenho |
| Prazos curtos e contribuições desiguais | Acompanhamento por checkpoint |

## Prioridades e abordagem

Caixa-preta com partições de equivalência e valores de fronteira. Ordem: derivar o oráculo, congelar a suite humana, rever a IA, executar as suites em separado, registar apenas defeitos reproduzíveis e avaliar a cobertura.

## Ambiente

macOS em Apple Silicon. Verificação inicial em Python 3.9.6 (não conforme); execuções válidas em Python 3.12.16. Runner `run_cases.py` fornecido e não modificado.
