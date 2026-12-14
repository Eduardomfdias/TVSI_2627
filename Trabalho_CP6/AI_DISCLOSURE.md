# Divulgação de Utilização de IA e Contribuições Individuais — T08, Grupo 5 (CP01–CP06)

Este documento constitui o registo oficial e consolidado da proveniência do material e da utilização de ferramentas de Inteligência Artificial pelo Grupo 5 ao longo dos checkpoints CP01 a CP06, bem como o registo das contribuições e papéis de cada elemento do grupo.

Substitui formalmente a secção que havia sido indevidamente acrescentada ao ficheiro original `TVSI_T08_Students_B1.0/AI_PROVENANCE.md` (o qual foi integralmente reposto ao estado original do docente; o histórico das alterações e diffs encontra-se preservado na pasta de evidências `evidence/baseline_restauro_20261122/`).

---

## 1. Material de IA Fornecido pelo Docente (Fixture de Teste)

| Item | Origem Declarada pelo Docente | Utilização pelo Grupo 5 |
|---|---|---|
| `app/ai_candidates.json` (AI-01 a AI-12) | "Codex assistant … system identity GPT-6; no independently recorded model snapshot" (`AI_PROVENANCE.md`, 20/10/2026). Fixture curado pelo docente com erros e inconsistências intencionais | Auditado e classificado no CP03 contra o oráculo independente das BR (2 aceites, 1 revisto, 9 rejeitados). Executado no CP04 e CP05 no seu formato original sem qualquer alteração aos inputs ou expectativas |

> [!NOTE]
> O fixture fornecido não mede o desempenho de nenhum modelo de IA autónomo e não permite extrapolar conclusões gerais sobre a superioridade de humanos ou de modelos de IA. Trata-se estritamente de um artefacto de teste curado para efeitos pedagógicos.

---

## 2. Distinção de Papéis nos Registos de Execução

Em conformidade com as boas práticas de auditoria de software, a documentação e os registos do Grupo 5 distinguem claramente cinco papéis distintos:

1. **Utilizador da Ferramenta de IA (`AI Tool User` / `AI Assistant`):** O membro do grupo que operou a ferramenta tecnológica de assistência de IA (ex.: Eduardo Dias nas sessões Claude Code do CP05 e CP06) para automação, scripts de suporte ou rascunhos de documentação. A IA não detém autoridade de validação nem substitui o julgamento humano.
2. **Operador da Execução (`Operator` / `Runner`):** O indivíduo ou sessão técnica que invocou o comando do runner no sistema operativo (`RUN-CP4`: Rui Carneiro; `RUN-CP5-20261122-212810` e `RUN-CP6-20261205-183401`: Eduardo Dias, através de sessões Claude Code na sua máquina; `RUN-CP6-RUI-20261209-095500`: Rui Carneiro, execução individual de 49 casos na sua máquina macOS 26.7.3 em Python 3.9.6 com 0 divergências face ao run 3.12.16; para o `RUN-CP5` foi confirmado a 06-12-2026, igual ao workbook entregue no CP05, tendo uma nota intermédia de 05-12 que indicava Rui Carneiro sido corrigida no `ENVIRONMENT.txt`).
3. **Autor do Caso de Teste (`Author`):** O responsável pelo desenho conceptual e especificação dos casos de teste (ex.: Eduardo Dias e Rui Carneiro para a suite humana `H-01..H-16` no CP02; equipa conjunta para os casos de lacuna `F-31..F-49`).
4. **Revisor / Supervisor (`Reviewer` / `Supervisor`):** O elemento humano responsável pela revisão técnica ou supervisão de uma atividade ou execução (ex.: no charter `Trabalho_CP1/CP1.md`, a classificação/revisão dos candidatos de IA foi atribuída a Érica Moreira, que figura como `Sup: Érica Moreira` em `RUN-AI`; Eduardo Dias figurou como `Sup` em `RUN-CP4`).
5. **Validador Humano (`Validator`):** O elemento humano que inspecionou e atestou nominalmente a conformidade de expectativas ou veredictos com a especificação BR-01..BR-08 (ex.: nos registos históricos da folha `Executions`, `H-01..H-16` no CP04 regista `Val: Érica Moreira`, `RUN-AI` e `F-17..F-30` no CP04 registam `Val: Beatriz Barbosa`, e `RUN-CP5` regista `Val: Eduardo Dias, Érica Moreira, Beatriz Barbosa`; no CP06, as expectativas `F-31..F-49` foram validadas nominalmente por Rui Carneiro em 05-12-2026, com registo em `validacao_gap_cases.md`).

> [!IMPORTANT]
> **Divergência pendente de confirmação nominal (Érica Moreira vs. Beatriz Barbosa):** No charter (`Trabalho_CP1/CP1.md`) e no relatório §1, a revisão dos candidatos de IA foi planeada como responsabilidade de **Érica Moreira** (que figura como supervisora `Sup: Érica Moreira` em `RUN-AI`), enquanto nos registos de `Executions` do CP04 a validação dos resultados de `RUN-AI` e de `F-17..F-30` surge atribuída a **Beatriz Barbosa** (papel planeado de defeitos e cobertura). Dado que não existe ainda confirmação escrita individual de ambas nem registos de commits Git individuais que fechem esta divisão, nenhuma versão é escolhida arbitrariamente: a reconciliação final entre revisão/classificação de IA e validação de `RUN-AI`/`F-17..F-30` permanece **pendente de confirmação nominal por Érica Moreira e Beatriz Barbosa** (`CP6_pendentes.md` #5).

---

## 3. Utilização de IA pelo Grupo ao Longo dos Checkpoints

O modelo exato só é registado quando a ferramenta o expôs de forma auditável durante a respetiva sessão. Onde isso não ocorreu nos checkpoints iniciais, regista-se "não registado" em vez de especular.

| Checkpoint | Data | Ferramenta / Modelo | Finalidade e Âmbito | Material Fornecido | Prompts / Transcrições | Edições Humanas | Validação Humana Independente |
|---|---|---|---|---|---|---|---|
| **CP01** | 2026-10-22 | Claude (Anthropic). Interface/modelo: não registados | Estruturação inicial do project charter; rascunho da revisão estática | `BusinessRules.md`, `StudentAssignment.md` | Não guardados historicamente | Estruturação e adaptação do charter | Interpretações conferidas manualmente contra BR-01..BR-08 (`CP1.md` §9) |
| **CP02** | 2026-10-28/30 | Claude Sonnet (Claude Code). Modelo exato por sessão não registado | Apoio na sistematização de partições de equivalência e valores fronteira | `BusinessRules.md` | Não guardados | Desenho e seleção dos 16 casos humanos | Casos H-01 a H-16 congelados manualmente e conferidos contra as regras |
| **CP03** | 2026-11-08/09 | Claude Sonnet 4.6 (Claude Code) | Apoio na classificação dos 12 candidatos IA; rascunho de `verify_br05_independence.py` | `BusinessRules.md`, `ai_candidates.json`, suite humana | Não guardados | Ajustes nas justificações de rejeição | Expectativas de todos os casos conferidas contra o oráculo normativo |
| **CP04** | 2026-11-15/17 | Claude Code (sessões de trabalho no repositório) | Scripts de suporte (`audit_cp4.py`, `update_workbook_cp4.py`); apoio na redação de relatórios | Repositório de trabalho | Não guardados | Revisão dos textos de entrega | Auditoria posterior demonstrou que `audit_cp4.py` não detetou corrupção de referências no Excel; validação humana refeita no CP05 |
| **CP05** | 2026-11-22 | Claude Code (duas sessões na máquina de Eduardo Dias): Sessão A ("Opus 5.5"); Sessão B ("Sonnet 4.6" / "Opus 5.5") | Análise de lacunas de CP04; codificação de `tools/oracle.py`; geração do desenho de `gap_cases.json`; re-execução 3.12; `build_workbook.py` | Repositório integral; `Trabalho_CP5/CP5.md` | Rascunho inicial do prompt arquivado em `ai_log/` | Revisão integral do workbook, eliminação de causas-raiz em código e saneamento de rastreabilidade | Oráculo testado contra as BR; tabela de validação humana dos casos F-31..F-47 criada como pendência |
| **CP06** | 2026-12-05 | Claude Code (CLI), modelo exposto na sessão: **Claude Opus 5.5** (`claude-opus-5-5`) | Acrescentar F-48/F-49 ao desenho; verificar expectativas com `oracle.py`; preparar a tabela de validação; executar o RUN-CP6 na cópia de `app/`; reexecutar P-BR05/P-ROB em 3.12; atualizar o workbook e gerar CSV; redigir os rascunhos do relatório final, de `DEMO.md`/`demo.sh` e de `CP6_pendentes.md` | Repositório do grupo e pacote do docente; prompt CP06 | Prompt arquivado em `Trabalho_CP6/ai_log/CP6_prompt_claude_code.md` | Commits, versão Word e ZIP feitos por Eduardo Dias; revisão do rascunho pelo grupo pendente (CP6_pendentes #1) | Expectativas F-31..F-49 validadas por **Rui Carneiro** em **05-12-2026** antes da execução; resultados lidos dos `.results.json` do runner; consistência verificada (`evidence/verificacao_consistencia.txt`) |

---

## 4. Matriz de Contribuições Individuais dos Elementos do Grupo

Para assegurar rigor académico, a matriz abaixo discrimina as atividades realizadas, a assistência de IA recebida, as revisões humanas conduzidas e as tarefas pendentes de cada membro. **Confirmação individual obrigatória:** cada elemento do grupo deve confirmar por escrito a exatidão da respetiva linha antes da submissão final (`CP6_pendentes.md` #5); até essa confirmação nominal, nenhuma contribuição pendente é dada como encerrada.

| Membro | Trabalho Efetivamente Realizado | Trabalho Assistido por IA | Trabalho Revisto / Validado por Humanos | Trabalho Ainda Pendente |
|---|---|---|---|---|
| **Eduardo Dias** (pg61456) | Coordenação geral; redação do project charter (CP01); reposição da baseline do docente no CP05; operação do RUN-CP5, RUN-CP6 e controlos P-BR05/P-ROB em 3.12.16; preparação do workbook (gravação de valores cacheados e `fullCalcOnLoad="1"` no commit `78709cb`, atribuído a LibreOffice sem log arquivado) e da demonstração | Estruturação de documentos, scripts de apoio, workbook e rascunhos via Claude Code | Revisão e aprovação das regras de precedência BR-05; validação dos resultados do RUN-CP5 e revisão do rascunho do relatório | Revisão final após feedback de 9/12 (`CP6_pendentes.md` #1); geração e verificação de paginação (4–6 páginas) da versão Word (`.docx`); confirmação nominal da sua linha (`CONFIRMACAO_CONTRIBUICOES_CP06.md`, #5); futuro commit de fecho e pacote ZIP definitivo (#6) |
| **Rui Carneiro** (pg63791) | Desenho da suite humana (com Eduardo Dias); auditoria técnica de integridade; engenharia de rastreabilidade no workbook; eliminação de ligações espúrias em Coverage; preparação do pacote CP05; validação nominal das expectativas F-31..F-49 (05-12-2026); execução individual de 49 casos (`final_cases` 30 + `gap_cases_cp6` 19) no `RUN-CP6-RUI-20261209-095500` (09-12-2026, Python 3.9.6, 0 divergências face a 3.12.16) | Apoio na refatoração de `build_workbook.py` e simulação matemática de fórmulas Excel | Verificação manual do oráculo das BR; conferência de casos fronteira e validação nominal de F-31..F-49 antes da execução | Consolidação da confirmação escrita de todos os membros (`CP6_pendentes.md` #5); caso DEF-02 na apresentação (#4) |
| **Érica Moreira** (pg65641) | Revisão estática REV-03 (análise da fronteira de 5000 g em BR-04); nos registos históricos consta na supervisão de `RUN-AI` e na validação de execuções da suite humana (`H-01..H-16` no CP04 e `RUN-CP5`) | Formulação de rascunhos de interpretação de normas | Verificação de que a regra BR-04 resolve REV-03 sem consulta à implementação | Reprodução cruzada noutra máquina (`CP6_pendentes.md` #2); demo DEF-04 + AI-09 (#4); **confirmação nominal da sua linha e da divisão de revisão/validação dos candidatos IA face ao charter** (#5) |
| **Beatriz Barbosa** (pg63744) | Caracterização dos defeitos de implementação e defeitos de fixture; revisão estática REV-04 (precedência de validação em BR-05); nos registos históricos consta na validação de `RUN-AI`, `F-17..F-30` (CP04) e `RUN-CP5` | Apoio na formulação comparativa de sintomas observados | Verificação da separação rigorosa entre dados do fixture (DATA) e defeitos do software (DEF) | Abertura e validação visual do workbook `TestResults_T08_CP06_template.xlsx` no Microsoft Excel (`CP6_pendentes.md` #3); demo DEF-03 (#4); **confirmação nominal da sua linha e da divisão de revisão/validação dos candidatos IA** (`CONFIRMACAO_CONTRIBUICOES_CP06.md`, #5) |

---

## 5. Limitações e Declarações Éticas

1. **Independência do Oráculo:** O oráculo em `tools/oracle.py` foi programado com apoio de IA com base nas BR. Para mitigar o risco de circularidade, as expectativas dos novos casos foram verificadas termo a termo e dependem de confirmação manual independente.
2. **Prompts Históricos:** Os prompts das sessões de trabalho de CP01 a CP04 não foram arquivados na altura em que decorreram as sessões. Esta lacuna histórica é irreversível e encontra-se expressamente declarada.
3. **Não-Atribuição Indevida:** Nenhuma validação humana é dada como concluída sem que tenha existido conferência nominal efetiva. Onde tal confirmação ainda não ocorreu, o registo permanece rigorosamente identificado como "pendente" ou "a confirmar pelo grupo".

4. **CP06 — operador das execuções:** o RUN-CP6-20261205-183401 foi executado pela sessão Claude Code na máquina de Eduardo Dias, a pedido dele, e regista `Tester: Eduardo Dias`. A IA não fez nenhuma validação humana: a coluna "Validado por" de `validacao_gap_cases.md` foi preenchida só depois da confirmação do grupo (Rui, 05-12-2026).
5. **Correção de âmbito:** o P0 "corrigir shipping.py" e o P1 "100% PASS" do plano do CP05 foram retirados no CP06 (ver `CP6_pendentes.md` §2).
