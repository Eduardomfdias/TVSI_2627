# Prompt CP06 — TVSI T08 Grupo 5 (colar no Claude Code, na raiz do repositório TVSI_2627)

## Dados a confirmar ANTES de começar (Eduardo preenche)

- Tester / operador das execuções CP06: **Eduardo Dias**  ← alterar se for outro
- Validador humano dos casos F-31..F-49: **_____________** (nome) · data: **____-12-2026**
- Responsáveis pela demo: Eduardo → DEF-01 (H-07) · Rui → DEF-02 (H-03) · Beatriz → DEF-03 (H-10) · Érica → DEF-04 (H-14) + AI-09/DATA-03  ← alterar se necessário

Se algum destes campos estiver vazio, PARA e pergunta-me antes do passo correspondente. Nunca preenchas nomes de validadores ou testers por tua conta.

---

## Contexto

Prazo do CP06: **9 de dezembro de 2026, 08:59**. O CP06 pede artefactos quase finais: rascunho do relatório de 4–6 páginas (sem anexos), workbook completo ou quase, registos de desenho T08 (suite humana congelada, decisões sobre os candidatos IA, comparação de suites), evidências de execução, defeitos reproduzíveis, cobertura e limitações, charter, contribuições individuais, declaração de IA, uma demonstração preparada e a lista das correções que faltam, com responsáveis.

Lê primeiro `CLAUDE.md`, `TVSI_T08_Students_B1.0/StudentAssignment.md`, `TVSI_T08_Students_B1.0/BusinessRules.md`, `Trabalho_CP5/Relatorio_CP5.md`, `Trabalho_CP5/AI_DISCLOSURE.md` e `Trabalho_CP5/runs/RUN-CP5-20261122-212810/`. Todas as regras do `CLAUDE.md` são obrigatórias.

## Regras invioláveis

1. Estamos a **testar** software fornecido. **Nunca editar `shipping.py` nem `run_cases.py`**, e não "corrigir defeitos". O plano do CP05 tinha como P0 "Resolver os quatro defeitos em shipping.py" e como P1 "100% PASS". Isso foi um erro de âmbito e tem de ser registado como correção no CP06 (ver passo 7). O `Relatorio_CP5.md` não se altera, porque é histórico entregue.
2. Não tocar em `TVSI_T08_Students_B1.0/` nem em `TVSI_T08_Students_B1.0_nao_mexer/`. As execuções correm sempre numa cópia em `Trabalho_CP6/runs/<RUN-ID>/app/`.
3. Nunca inventar resultados. Se o Python 3.10 ou superior não estiver disponível, regista BLOCKED e para.
4. Nunca sobrescrever runs anteriores. Cada run tem um ID único.
5. As expectativas vêm só das BR, nunca do output da aplicação nem do código.
6. A validação humana não pode ser feita por IA. Preparas o material e eu confirmo.
7. Tudo em português de Portugal. Sem personas inventadas ("Senior QA Engineer", "Lead Auditor"…): os documentos são do Grupo 5.
8. Faz commit no fim de cada passo concluído, num branch novo `cp06`. **Não faças push sem eu pedir.**

---

## Passo 0 — Preparação

```bash
git checkout -b cp06
diff -rq TVSI_T08_Students_B1.0_nao_mexer TVSI_T08_Students_B1.0 -x .DS_Store   # só os 2 .results.json podem aparecer
/opt/homebrew/bin/python3.12 --version
mkdir -p Trabalho_CP6/{runs,evidence,tools,ai_log}
```

Copia `Trabalho_CP5/TestResults_T08_CP05.xlsx` para `Trabalho_CP6/TestResults_T08_CP06.xlsx`, mantendo a estrutura. Guarda este prompt em `Trabalho_CP6/ai_log/CP6_prompt_claude_code.md`.

## Passo 1 — Casos neutros de DEF-04 (desenho antes de execução)

Acrescenta à cópia dos gap cases em `Trabalho_CP6/gap_cases_cp6.json` (e ao respetivo `.design.json`) os dois pontos interiores neutros que o CP05 recomendou, derivados só da BR-04:

- F-48: `{"weight": 12500, "zone": "REMOTE", "express": true}` → `UNAVAILABLE / null`
- F-49: `{"weight": 15000, "zone": "REMOTE", "express": true}` → `UNAVAILABLE / null`

Os F-46 e F-47 ficam como estão (a limitação já está declarada). Verifica todas as expectativas F-31..F-49 com `Trabalho_CP5/tools/oracle.py`, sem nunca importar `shipping.py`. Faz commit do desenho congelado **antes** de qualquer execução.

## Passo 2 — Validação humana (PARAR AQUI)

Gera `Trabalho_CP6/validacao_gap_cases.md` com uma tabela F-31..F-49: input, esperado, BR aplicável, derivação passo a passo a partir do texto da BR e colunas vazias "Validado por" e "Data".

**Mostra-me a tabela e espera.** Só preenches o nome e a data quando eu confirmar, caso a caso ou em bloco. Se eu discordar de alguma expectativa, corriges o desenho, fazes novo commit e não executas esse caso até eu voltar a confirmar.

## Passo 3 — Execução oficial CP06

Cria `RUN-CP6-<AAAAMMDD-HHMMSS>` em `Trabalho_CP6/runs/`, com cópia limpa de `app/`, `sha256_before.txt`/`sha256_after.txt` da baseline e `ENVIRONMENT.txt` (Run ID, data UTC, SO, Python, comando exato, build T08-B1.0, **Tester com o nome dos Dados a confirmar**). Executa com `/opt/homebrew/bin/python3.12 -E -s run_cases.py <suite>.json`:

1. `gap_cases_cp6.json` (F-31..F-49, já validados)
2. `final_cases.json` (os 30 do CP04), como regressão de consistência face ao CP05

Guarda os `.results.json` com o Run ID no nome, o stdout e o `exit_codes.txt`. Compara a final com o RUN-CP5 em `comparacao_cp5.txt`. Qualquer FAIL nos gap cases é classificado só pelo sintoma black-box: ou é suporte a um DEF existente (diz qual) ou é um defeito novo. Neste último caso, reproduz 3 vezes em processos novos (`reproducoes_isoladas.txt`) e cria DEF-05 com setup, passos, regra, esperado/observado, evidência e severidade justificada, sem especular sobre causas no código.

## Passo 4 — Controlos de processo em Python 3.10+

Os testes P-BR05-01..04 e P-ROB-01..05 só foram executados em Python 3.9.6 (CP04). Descobre como foram produzidos (`Trabalho_CP3/verify_br05_independence.py`, `Trabalho_CP4/test_auditor_robustness.py`, `Trabalho_CP4/evidence/runner_robustness_evidence.json`, `br05_independence_cp4.json`) e volta a executá-los dentro do run CP06 em 3.12, numa cópia e sem alterar os scripts originais. Se precisares de adaptar algum, a cópia vai para `Trabalho_CP6/tools/` e a diferença fica explicada. Regista os resultados e compara com os de 3.9.6.

## Passo 5 — Workbook CP06

Atualiza `TestResults_T08_CP06.xlsx`, sem partir a estrutura do template nem as fórmulas da folha Coverage (adapta `Trabalho_CP5/tools/build_workbook.py` numa cópia em `Trabalho_CP6/tools/`):

- Test Cases: F-48 e F-49 com técnica, prioridade e ligação a R04.
- Executions: todas as execuções do RUN-CP6 com build, SO, Python, data, tester, output observado exato, ficheiro de evidência e veredicto.
- Defects: suporte novo nos DEF existentes e eventual DEF-05.
- Coverage: recálculo. Escreve os valores esperados em `Trabalho_CP6/evidence/coverage_valores_esperados.txt` e confirma que coincidem com as fórmulas.
- Abre o ficheiro com openpyxl e confirma que não há erros.

## Passo 6 — Rascunho do relatório final

Cria `Trabalho_CP6/Relatorio_Final_rascunho.md`. Tem de ter **4–6 páginas sem anexos (cerca de 2000–2600 palavras no corpo)**, escritas com frases normais e não como um texto de auditoria. Estrutura do enunciado:

1. Âmbito, riscos e abordagem (resumo do charter, ambiente, papéis)
2. Revisão estática (REV-01..04 e resolução pelo texto das BR)
3. Desenho e oráculo (partições e fronteiras, suite humana congelada antes de abrir o material IA, classificação dos 12 candidatos com accept/revise/reject e justificação, suite final)
4. Execuções e findings (tabela por suite, DEF-01..04 (+05), DATA-01..03, redundâncias)
5. Comparação humano vs IA em suites do mesmo tamanho (T6) e conclusões limitadas a este material
6. Cobertura, lacunas, riscos residuais e limitações (incluindo F-46/F-47 e a execução numa só máquina)
7. Contribuições individuais e declaração de IA (ferramenta, finalidade, material usado, verificação independente)

Os anexos vão depois: inventário de evidências, tabelas completas e histórico CP01–CP05. Todos os números têm de bater com o workbook e com os `.results.json`, e no fim confirmas isso numa secção "Verificação de consistência" no ficheiro de checklist do passo 8.

## Passo 7 — Guião de demonstração

Cria `Trabalho_CP6/DEMO.md` para a aula de 9/12. Para cada membro (ver Dados a confirmar) incluis: caso, input JSON, regra, esperado derivado à mão a partir da BR (com a conta, por exemplo 5 € + 4 € = 9 €), comando exato para reproduzir numa cópia limpa, output real observado no RUN-CP6, ficheiro de evidência e 2–3 frases que a pessoa tem de saber dizer. Inclui também a sequência T08 que a demo tem de mostrar: suite humana congelada → revisão dos candidatos IA (AI-05/06/09 como falsos PASS ou expectativas erradas) → comparação de suites. Acrescenta um script `Trabalho_CP6/tools/demo.sh` que cria a cópia limpa e corre os casos da demo um a um.

## Passo 8 — Correções pendentes e entrega

Cria `Trabalho_CP6/CP6_pendentes.md` com:

- Uma tabela curta das correções que faltam até 15/12, cada uma com responsável com nome (nunca "a definir") e um critério de conclusão. Inclui obrigatoriamente: rever o rascunho do relatório depois do feedback de 9/12, reprodução cruzada noutra máquina (Érica), fechar o workbook (Beatriz), guião da apresentação de 15 min (todos).
- A nota de correção do erro de âmbito do CP05: o P0 "corrigir shipping.py" e o P1 "100% PASS" foram retirados porque o enunciado exige manter o objeto de teste inalterado. O sucesso mede-se pela qualidade do desenho, das evidências e dos relatórios, não pelo número de PASS.
- A secção "Verificação de consistência" do passo 6.

Atualiza `Trabalho_CP5/AI_DISCLOSURE.md` numa cópia `Trabalho_CP6/AI_DISCLOSURE.md` com a linha do CP06 (Claude Code, modelo exposto na sessão, finalidade, prompt arquivado em `ai_log/`, validação humana feita por quem e quando).

No fim:

```bash
diff -rq TVSI_T08_Students_B1.0_nao_mexer TVSI_T08_Students_B1.0 -x .DS_Store
```

Gera `TVSI_T08_Grupo5_CP06.zip` (baseline + Trabalho_CP1..CP6 + README, sem a pasta `_nao_mexer`) e `TVSI_T08_Grupo5_CP06.zip.sha256`, testa o ZIP e faz o commit final no branch `cp06`.

## Resumo final que me deves dar

Termina com um resumo curto: o que ficou feito, os resultados do RUN-CP6 (PASS/FAIL/BLOCKED por suite), se apareceu algum defeito novo, a contagem de palavras do corpo do relatório, o que ficou bloqueado ou por confirmar e o hash do ZIP.