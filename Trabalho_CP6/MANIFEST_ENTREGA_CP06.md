# MANIFESTO DE ENTREGA (PRÉ-FECHO / NÃO DEFINITIVO) — CP06
## Projeto TVSI 2026/27 — T08 — Grupo 5

- **Projeto:** TVSI 2026/27 — Universidade do Minho (Tecnologias e Verificação de Sistemas de Informação)
- **Trabalho:** T08 — Desenho de Testes com Assistência de IA (Build `T08-B1.0`)
- **Grupo e autores:** Grupo 5 — Eduardo Dias (`pg61456`), Rui Carneiro (`pg63791`), Érica Moreira (`pg65641`), Beatriz Barbosa (`pg63744`)
- **Data de atualização:** 2026-12-14
- **Estatuto deste documento:** **Manifesto pré-entrega (NÃO definitivo)** — o manifesto definitivo do pacote só pode ser emitido após a geração e validação integral do arquivo ZIP final.
- **Nota sobre `MANIFEST_ENTREGA.md` (raiz):** corresponde ao registo histórico imutável do CP04 e não representa o manifesto do CP06.

---

## 1. Linhagem de Commits e Estado dos Artefactos

1. **Commit de origem do CP06:** `29d459122ec933fc76150952feafd2c75a57f109` (`CP06: Relatorio_CP6.md com correções ao relatório Word e capítulo CP06`).
2. **Commit de reconciliação documental (publicado em `origin/main`):** `6d5a900a00d3f01186514a76697f7512d6520f2e`.
3. **Commit pós-auditoria (publicado em `origin/main`):** `de99f236ce255745fe291339c47e13ed88e0c53f`.
4. **Commit base atual em `origin/main`:** `769ebf04833f920b2565d612b55f91a4f406840d` (`CP06: Relatorio_CP6.docx` — versão Word de `Relatorio_CP6.md`, para copiar para o documento cumulativo).
5. **Commit de auditoria controlada e execução individual Rui:** a publicar sobre `769ebf0` com `RUN-CP6-RUI-20261209-095500` (49 testes reais), atualização dos workbooks (234 execuções), atualização documental e `Trabalho_CP6/AUDITORIA_FINAL_CP06.md`.
6. **Futuro commit de fecho da entrega:** ainda **não criado** — aguardará fecho das pendências bloqueantes e autorização final.
7. **Estado dos artefactos finais:**
   - Relatório Markdown (`Trabalho_CP6/Relatorio_Final_rascunho.md`): reconciliado (**1872 palavras** no corpo, **34/34 `OK`** em `verificacao_consistencia.py`).
   - Relatório Word de 4–6 páginas (gerado a partir de `Relatorio_Final_rascunho.md`, excluindo anexos): **inexistente / pendente** (nota: `Trabalho_CP6/Relatorio_CP6.docx` corresponde apenas à versão Word de `Relatorio_CP6.md` e não substitui o relatório final de 4–6 páginas).
   - Workbook oficial (`Trabalho_CP6/TestResults_T08_CP06_template.xlsx`): 234 execuções (185 históricas + 49 de Rui Carneiro), valores cacheados gravados com `fullCalcOnLoad="1"`, 0 divergências face aos 6 CSVs; validação visual no Microsoft Excel **pendente**.
   - Confirmações individuais (`Trabalho_CP6/CONFIRMACAO_CONTRIBUICOES_CP06.md`): **pendentes** (incluindo esclarecimento Érica Moreira / Beatriz Barbosa).
   - Reprodução cruzada em Python 3.10+ (`RUN-CP6X-*`, `Trabalho_CP6/INSTRUCOES_REPRODUCAO_CRUZADA.md`): **pendente de execução**.
8. **Estado do ZIP e do `.sha256`:** **NÃO GERADOS** (bloqueados até resolução ou aceitação expressa das pendências acima; nenhum nome ou hash fictício de ZIP final é declarado).

---

## 2. Âmbito Previsto do Pacote de Entrega CP06

### Incluídos no âmbito previsto
- `TVSI_T08_Students_B1.0/` (baseline oficial do docente, intacta)
- `Trabalho_CP1/`, `Trabalho_CP2/`, `Trabalho_CP3/`, `Trabalho_CP4/`, `Trabalho_CP5/`, `Trabalho_CP6/`
- `README.md`, `CLAUDE.md`
- Este manifesto (`Trabalho_CP6/MANIFEST_ENTREGA_CP06.md`, excluído da tabela abaixo para evitar dependência circular de hash)

### Excluídos do pacote de entrega
- `*_nao_mexer*` (cópias locais de segurança/referência)
- `historico/` (relatórios consolidados e auditorias históricas CP04/CP05 movidos via `git mv`)
- `.git/`, `.gitignore`, `.DS_Store`, `__pycache__/`, `*.pyc`, ambientes virtuais, ficheiros temporários (`~$*`, `*.tmp`) e cache
- Pacotes ZIP anteriores (`TVSI_T08_Grupo5_CP03.zip`, `TVSI_T08_Grupo5_CP04.zip*`, `TVSI_T08_Grupo5_CP05.zip*`)
- `MANIFEST_ENTREGA.md` (registo histórico do CP04) e `testResults.md` (artefacto auxiliar de raiz anterior)

---

## 3. Inventário Criptográfico SHA-256 (221 ficheiros elegíveis no estado atual)

| Ficheiro | Bytes | SHA-256 |
|---|---:|---|
| `CLAUDE.md` | 3,508 | `e5ab7f801ebd12559513cea3996aa1882c9f495dcae5d563b6b3c393affe144d` |
| `README.md` | 18,041 | `09adc140dbf2dc348fde63a93c110854d43983d62befefa9cb5a693017756f19` |
| `TVSI_T08_Students_B1.0/AI_PROVENANCE.html` | 2,826 | `3ea599d9581c9002ec8b8c10acbb2c19a48124b982bdaadd379b22f8df6b703d` |
| `TVSI_T08_Students_B1.0/AI_PROVENANCE.md` | 1,520 | `b254a4ea17c1ae0776eda3426460681f5e836cfbf3704c09bb9bbbc14e29e676` |
| `TVSI_T08_Students_B1.0/BusinessRules.html` | 4,058 | `73c84d8502d9a762b29143788bac66d19bc48ec1acf5bedae249945d52d27a6e` |
| `TVSI_T08_Students_B1.0/BusinessRules.md` | 2,693 | `a0afab852b1623104ec7a964d95f1e197d45337e1a8b4d336aa09078c707e6d8` |
| `TVSI_T08_Students_B1.0/START_HERE.html` | 3,417 | `6f847c364b50aea4897d8cb4a478a8cf5b41fb8cd78e47661726d8c80b72f348` |
| `TVSI_T08_Students_B1.0/START_HERE.md` | 2,034 | `f211b901987a97f44591e2312caf5c58a5063ef9da699168524051c93056cddf` |
| `TVSI_T08_Students_B1.0/StudentAssignment.html` | 5,657 | `380952f83324f8444f0c3c1059cb0dbdaba581914cb5d34e45aacc9a332ea185` |
| `TVSI_T08_Students_B1.0/StudentAssignment.md` | 4,044 | `871ab128db61a2297e65df6bbe9b60d1e45e1ec1704d49f070d6145903ef79af` |
| `TVSI_T08_Students_B1.0/TestResults_T08_Template.xlsx` | 25,604 | `b9165a30a2889c2d35b761d1d296c8e04b32c9c25ebf56cde8d22f89c82e7c69` |
| `TVSI_T08_Students_B1.0/app/ai_candidates.json` | 2,313 | `d526115a176803dca2d3c547072b46af615b4a6b4f2927b6cd11d710e02e2f81` |
| `TVSI_T08_Students_B1.0/app/ai_candidates.results.json` | 3,757 | `c802c963a533f10e2179fa4fc8ff7dafa8b9d992d52f1c37b832afde38491555` |
| `TVSI_T08_Students_B1.0/app/human_cases.json` | 195 | `ffe07ffc79ef6d516abea5dc63c63c77f1bdd7904d36ed2e599fafc9b2486120` |
| `TVSI_T08_Students_B1.0/app/human_cases.results.json` | 461 | `7a80d2519815908be981d945946c74af4c0cb61a31954d934bf257aa8a80fe5a` |
| `TVSI_T08_Students_B1.0/app/run_cases.py` | 1,251 | `36e1f23173dbf7c4e187910e65e1e02c7bcdea963c8f1b4b68425f60eb36c293` |
| `TVSI_T08_Students_B1.0/app/shipping.py` | 628 | `693d5db56573f0458c99d8ab00073cb99400133c40d3f3eb5294033aa8029077` |
| `Trabalho_CP1/CP1.md` | 6,892 | `75750f810997fb1537dcde6fa2f96b8f49cd0c8b2f99dbd9dfed9de9597d3879` |
| `Trabalho_CP1/TestResults_T08_Template.xlsx` | 33,151 | `5bbe97aacc418cbf2fb2c6555e4d1d812f9acfb68d98a48c99ea83a78f9c0bef` |
| `Trabalho_CP2/CP2.md` | 13,756 | `09bd75c968114813b0ca2d800214ea9653888c357c7c230430eac7908f8e645d` |
| `Trabalho_CP2/Relatorio_CP2.md` | 12,676 | `cb00ceb0a319a7d3d40be5679674a75c8c755c32a237388ab2feacd92824fd83` |
| `Trabalho_CP2/human_cases.json` | 2,219 | `18d6d52445c09afaef1e8fd8d3509f0bb040d3d32d6e44359aa843ff707d7fca` |
| `Trabalho_CP2/human_cases.results.json` | 4,971 | `985641b54ebd741786b91c7e85300d35e8a07cbefc9e445ca52cef74b88e38d8` |
| `Trabalho_CP3/CP3.md` | 6,787 | `eab977f06306025ef2f1a75db75eeced4895f71ae03762eb1b38e0652b281d27` |
| `Trabalho_CP3/Relatorio_CP3.md` | 22,345 | `352a8b572daaa69eefec27cc7a575eb17c6516c27d76b34fcf829338a652d926` |
| `Trabalho_CP3/audit_project.py` | 13,455 | `75d6ded567dea1271f8ac6e927dea53416dde156a327a99244c85edbfd61b977` |
| `Trabalho_CP3/br05_independence.py312.json` | 6,171 | `c0b4c114d85bd29050bb536fba5a9bb965b648af66df43d09eab6295f42ebe74` |
| `Trabalho_CP3/br05_independence.results.json` | 6,160 | `dc94cb77e4f0ff6b7d5b1d3df0d91e34de52b9c98bb332c9b59cd7762a01568d` |
| `Trabalho_CP3/final_cases.json` | 2,926 | `1c281acc25633f164ae9c1683c452809a2d333a7ca860efe50fcffe42c23fd26` |
| `Trabalho_CP3/final_cases.results.json` | 6,491 | `2e45f0f76f78bc5c448d216138eb591d886215f3fe8d3141b391d9546e848eaa` |
| `Trabalho_CP3/final_cases.results.py312.json` | 6,503 | `11947899754c2672cc3cd11922c50d60079dbb162b85d5263bf1cd5f6d2ab343` |
| `Trabalho_CP3/verify_br05_independence.py` | 10,347 | `61e53b7e18449b64f7d3542cdc761d40b1699257bf13a6f5ee1a456d43a8ad6a` |
| `Trabalho_CP4/CP4.md` | 8,869 | `80509013fd2977a17082005d90a3ce6337b75497f0483db8e420765ff502eb5f` |
| `Trabalho_CP4/Relatorio_CP4.md` | 16,923 | `e1ed00c94938dafbfcc8c91157c88046a1d82cba4bc09736c41feabcc156fb6c` |
| `Trabalho_CP4/TVSI_T08_Students_B1.0_CP4/AI_PROVENANCE.html` | 2,826 | `3ea599d9581c9002ec8b8c10acbb2c19a48124b982bdaadd379b22f8df6b703d` |
| `Trabalho_CP4/TVSI_T08_Students_B1.0_CP4/AI_PROVENANCE.md` | 4,714 | `f365eef25a652acb4f8ec6d33d97dc73324b5dbcebaa85119ab2e86c1070d309` |
| `Trabalho_CP4/TVSI_T08_Students_B1.0_CP4/BusinessRules.html` | 4,058 | `73c84d8502d9a762b29143788bac66d19bc48ec1acf5bedae249945d52d27a6e` |
| `Trabalho_CP4/TVSI_T08_Students_B1.0_CP4/BusinessRules.md` | 2,693 | `a0afab852b1623104ec7a964d95f1e197d45337e1a8b4d336aa09078c707e6d8` |
| `Trabalho_CP4/TVSI_T08_Students_B1.0_CP4/START_HERE.html` | 3,417 | `6f847c364b50aea4897d8cb4a478a8cf5b41fb8cd78e47661726d8c80b72f348` |
| `Trabalho_CP4/TVSI_T08_Students_B1.0_CP4/START_HERE.md` | 2,034 | `f211b901987a97f44591e2312caf5c58a5063ef9da699168524051c93056cddf` |
| `Trabalho_CP4/TVSI_T08_Students_B1.0_CP4/StudentAssignment.html` | 5,657 | `380952f83324f8444f0c3c1059cb0dbdaba581914cb5d34e45aacc9a332ea185` |
| `Trabalho_CP4/TVSI_T08_Students_B1.0_CP4/StudentAssignment.md` | 4,044 | `871ab128db61a2297e65df6bbe9b60d1e45e1ec1704d49f070d6145903ef79af` |
| `Trabalho_CP4/TVSI_T08_Students_B1.0_CP4/TestResults_T08_Template.xlsx` | 33,151 | `5bbe97aacc418cbf2fb2c6555e4d1d812f9acfb68d98a48c99ea83a78f9c0bef` |
| `Trabalho_CP4/TVSI_T08_Students_B1.0_CP4/app/ai_candidates.json` | 2,313 | `d526115a176803dca2d3c547072b46af615b4a6b4f2927b6cd11d710e02e2f81` |
| `Trabalho_CP4/TVSI_T08_Students_B1.0_CP4/app/final_cases.json` | 5,431 | `ba189e0bd8cb0e1a42cbe375960ebb7f2ffd03f9c5381f7a7904de08ba34e796` |
| `Trabalho_CP4/TVSI_T08_Students_B1.0_CP4/app/human_cases.json` | 3,069 | `a839715a74626b5aab9074b58ddeabbeb00d0219f03033de447f1f905cca740c` |
| `Trabalho_CP4/TVSI_T08_Students_B1.0_CP4/app/run_cases.py` | 1,251 | `36e1f23173dbf7c4e187910e65e1e02c7bcdea963c8f1b4b68425f60eb36c293` |
| `Trabalho_CP4/TVSI_T08_Students_B1.0_CP4/app/shipping.py` | 628 | `693d5db56573f0458c99d8ab00073cb99400133c40d3f3eb5294033aa8029077` |
| `Trabalho_CP4/TestResults_T08_Template.xlsx` | 33,151 | `5bbe97aacc418cbf2fb2c6555e4d1d812f9acfb68d98a48c99ea83a78f9c0bef` |
| `Trabalho_CP4/audit_cp4.py` | 27,498 | `71b9cd523c1ce7f1eb70feab804c829be805654f90789684aec70d970ebc328e` |
| `Trabalho_CP4/evidence/br05_independence_cp4.json` | 6,160 | `dc94cb77e4f0ff6b7d5b1d3df0d91e34de52b9c98bb332c9b59cd7762a01568d` |
| `Trabalho_CP4/evidence/exit_codes.txt` | 191 | `c5e120156592fad739c3e97d012beaaae690b5b6d99dc1ca121d6b2311fd5fc1` |
| `Trabalho_CP4/evidence/run_00_human_HENV_20261022.results.json` | 461 | `7a80d2519815908be981d945946c74af4c0cb61a31954d934bf257aa8a80fe5a` |
| `Trabalho_CP4/evidence/run_01_human_20261115.results.json` | 5,263 | `4eac61a9baa0ef6f8726e900df4c47821e3f0629dc9def3ade48021313775215` |
| `Trabalho_CP4/evidence/run_02_ai_20261115.results.json` | 3,753 | `595aaf6927cacf3499ebeda794d8b2ed10b9f40084219eb3d84ea578097445ae` |
| `Trabalho_CP4/evidence/run_03_final_20261115.results.json` | 9,182 | `2f223e28072a550413214be3c85187108e8772f94f8b440dedcb294953d322f4` |
| `Trabalho_CP4/evidence/runner_robustness_evidence.json` | 1,380 | `317aee17be2d63a59aecce058d2d59e18b428a93955ab76b2525462196c5a307` |
| `Trabalho_CP4/final_cases.json` | 5,475 | `31714bcb90702751107b21a27cc77d0a7f62d59ef158c6ae415b6ba42e6d1ffd` |
| `Trabalho_CP4/final_cases.results.json` | 9,256 | `d00f1858342312e2e1358348069a4f1229f2631f79383ab93142473c22f905fe` |
| `Trabalho_CP4/human_cases_cp4.json` | 3,068 | `ba685beca4470cdfb4322ff9cd46c4f30df64685958a9449f3f863de0b89cc46` |
| `Trabalho_CP4/human_cases_cp4.results.json` | 5,271 | `a0627aa453bc45fb183fdf3ae1b300baad2b829f01707a1b1f0205ef92868e44` |
| `Trabalho_CP4/runs/RUN-CP4-20261115-162457/RUN_ID` | 24 | `cbf62b18da7a5a199bd9c8729ba9fd76855b7e53239c8c7ec8fe36d9f9753298` |
| `Trabalho_CP4/runs/RUN-CP4-20261115-162457/RUN_SUMMARY.md` | 1,526 | `0e0f0acede8a4449abf659a494c7c2085e75247ef493358a6ead5bcdfcee4fec` |
| `Trabalho_CP4/runs/RUN-CP4-20261115-162457/app/final_cases.json` | 2,926 | `1c281acc25633f164ae9c1683c452809a2d333a7ca860efe50fcffe42c23fd26` |
| `Trabalho_CP4/runs/RUN-CP4-20261115-162457/app/run_cases.py` | 1,251 | `36e1f23173dbf7c4e187910e65e1e02c7bcdea963c8f1b4b68425f60eb36c293` |
| `Trabalho_CP4/runs/RUN-CP4-20261115-162457/app/shipping.py` | 628 | `693d5db56573f0458c99d8ab00073cb99400133c40d3f3eb5294033aa8029077` |
| `Trabalho_CP4/runs/RUN-CP4-20261115-162457/br05_independence.py312.json` | 6,156 | `ccefc7a78c68f684502569db0d8b4e29fb18fafa7a12baf908a533b4f4b064b7` |
| `Trabalho_CP4/runs/RUN-CP4-20261115-162457/br05_independence.py39.json` | 6,158 | `e191953fd28cac55d5b8d0ec8e340acd0aba21a644b5a4dd9d0ba32230ddf5bb` |
| `Trabalho_CP4/runs/RUN-CP4-20261115-162457/exit_codes.txt` | 60 | `808bae2302e82bc6450767a311bcfc966ff93e7b328e7c6930849d578594179b` |
| `Trabalho_CP4/runs/RUN-CP4-20261115-162457/final_cases.results.py312.json` | 6,488 | `0f624d1782955487a05387c91b506811f7551ef5917c518209f97b98864912fb` |
| `Trabalho_CP4/runs/RUN-CP4-20261115-162457/final_cases.results.py39.json` | 6,490 | `dd69bf4099c2a9bbf65b4133aa33bf3e04706655a05b7db8ec3376f6d9005842` |
| `Trabalho_CP4/runs/RUN-CP4-20261115-162457/oracle_check.py` | 1,952 | `839d8fe4bf98b8ca2c154a44b1146f4942b984c52cf4ee1e6e74d3d17e22a19d` |
| `Trabalho_CP4/runs/RUN-CP4-20261115-162457/professor_sha256.after.txt` | 1,528 | `d5682a34d8147155084371e9b71b5b7c3ad93cf08ef527f576301dcc6e236f5a` |
| `Trabalho_CP4/runs/RUN-CP4-20261115-162457/professor_sha256.before.txt` | 1,528 | `d5682a34d8147155084371e9b71b5b7c3ad93cf08ef527f576301dcc6e236f5a` |
| `Trabalho_CP4/runs/RUN-CP4-20261115-162457/verificacao.txt` | 377 | `ff79715117cdd53fb7b2267fe3bf75073c94c0e430574995dc78e39f71a24b24` |
| `Trabalho_CP4/runs/ai_candidates_execution.json` | 3,758 | `40800223af69e26f46fc147078a2c8cec0b0fb4f44bbff0651ec755515355c23` |
| `Trabalho_CP4/runs/final_cases_execution.json` | 9,257 | `e8d49091dce018d825ea8dba6bf8bbc0dcf48a3e596b1482168b286219c60747` |
| `Trabalho_CP4/runs/final_cases_execution.py312.json` | 9,267 | `ae3d71c45dfad70c288b7cfa32cd5dc20ac964f691b7e80630d31d41579044d2` |
| `Trabalho_CP4/runs/human_17_execution.json` | 5,272 | `f29d0cd0f496f717ed0973f8ad366934055841a75658b747e205c15b21715ef2` |
| `Trabalho_CP4/test_auditor_robustness.py` | 8,298 | `6f207e168705ed0c9783290cf80d439f0b4668bb36fdd23834d5b6fc2f80bac8` |
| `Trabalho_CP4/tools/build_suites.py` | 3,007 | `fec848853120820f65b10266ae0f34bf0d16fb79693462885a7b2e67d9509e78` |
| `Trabalho_CP4/tools/update_workbook.py` | 13,880 | `9acd048a3996b674c741725459f914c0987cc0cf7c8dc0f7a930205fa8956164` |
| `Trabalho_CP4/update_manifest_and_zip.py` | 8,664 | `4bf4fee18df14e874b381e53c844a7c2b4e2d6eb5f7de5955fd4209bbf6f9102` |
| `Trabalho_CP4/update_workbook_cp4.py` | 54,539 | `6bbe8af8b54d1842d93ed0d6c64709d73fe06b81b96eaa40cf10ef853902b0d9` |
| `Trabalho_CP5/AI_DISCLOSURE.md` | 8,290 | `2e295cdd5399265a03c20dfaf57cf57b7eb5f65c3aa28a7e26b4404ca4d4ff2e` |
| `Trabalho_CP5/CP5.md` | 24,911 | `e1d586b4189c0689ded2681bb52e1ee9b8993572df53b52de5655c44db9ba46c` |
| `Trabalho_CP5/Relatorio_CP5.md` | 30,516 | `31a3820ff41c41a5050492ab994b04c9ff2ec086addc9193f2866daf6cc4bcc3` |
| `Trabalho_CP5/TestResults_T08_CP05.xlsx` | 46,825 | `74b236d86e4973dfa39f6b24a13e20363bee8b6c3add47672fc20142e5ef59d5` |
| `Trabalho_CP5/ai_log/CP5_prompt_claude_code.md` | 15,050 | `64ff7a8d22eb50b6c943f29e1d0ad265c50149ffe47d736813fdb247ce5dc9f8` |
| `Trabalho_CP5/ai_log/CP5_prompt_v1_original.md` | 15,050 | `64ff7a8d22eb50b6c943f29e1d0ad265c50149ffe47d736813fdb247ce5dc9f8` |
| `Trabalho_CP5/entregue/LEIA-ME.md` | 485 | `571c62b258849c9836c0e9298354a75cd2c4ba270a877c5aa6ed93d10d13f5f8` |
| `Trabalho_CP5/entregue/TestResults_T08_CP05.xlsx` | 36,589 | `3c387cf8d091892035cb684817fc0a6fc8cc6a44e10ced1797ef829142b28762` |
| `Trabalho_CP5/evidence/baseline_restauro_20261122/AI_PROVENANCE.md.versao_alterada` | 4,714 | `f365eef25a652acb4f8ec6d33d97dc73324b5dbcebaa85119ab2e86c1070d309` |
| `Trabalho_CP5/evidence/baseline_restauro_20261122/AI_PROVENANCE_acrescento_grupo.md` | 3,194 | `3395edc3be85f5216858142c29387be4b9d638a8501360d61872eda7bd5882d5` |
| `Trabalho_CP5/evidence/baseline_restauro_20261122/sha256_antes.txt` | 1,333 | `9036155a620dcda13d895daa5d0c1050160dc52f88e821e271d57abd3d2780d4` |
| `Trabalho_CP5/evidence/baseline_restauro_20261122/sha256_depois.txt` | 1,333 | `d005b2f53d6ca2c7338e89cdd517c535a1b6c575c64608be561337b3f1fdb0cd` |
| `Trabalho_CP5/evidence/baseline_restauro_20261122/sha256_original_professor.txt` | 1,137 | `efae8d97df0f00bd8a165ccfca39a579f3c9e7900b14b0df62acc739efed7521` |
| `Trabalho_CP5/evidence/coverage_valores_esperados.txt` | 1,450 | `bcd78600886df9d14847b8a12e88a4e622e37c3f24d73f5fb9d211490c5d5b54` |
| `Trabalho_CP5/evidence/legacy/AI_PROVENANCE_secao_grupo.diff` | 4,136 | `27723da816995e8c7cd633357d207ca2bf75c66e83f493d1985c0a6ef3c8f023` |
| `Trabalho_CP5/evidence/legacy/ai_candidates.results.json` | 3,757 | `c802c963a533f10e2179fa4fc8ff7dafa8b9d992d52f1c37b832afde38491555` |
| `Trabalho_CP5/evidence/legacy/baseline_sha256_estado_atual.txt` | 489 | `1b7585135593f2dc4123bdf615b50dfddc416522f705a8d3b277a5ce5de6863b` |
| `Trabalho_CP5/gap_cases.design.json` | 5,745 | `0285e8ce916bfa96c38d8a4eb30233f5ca27156e7b29d81cf7a154353b35ad41` |
| `Trabalho_CP5/gap_cases.json` | 3,115 | `f361169c0ce813f07d0ecd78d719a29142a7a97220cf1f9df12669032ed07922` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212747/ABORTED.md` | 430 | `9a0eb28d2ecb44a61dbc1c93514e07a169cd6e49f6e5e7f1373c49409c751e88` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212747/ENVIRONMENT.txt` | 235 | `5eedf222e18333200d2ae07fbd9ddc3b9447bf4264042fffa0800ab33b0f116a` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212747/RUN_ID` | 24 | `1afb1f7d90bbe94e08d4689392b6959741a3b7053d461e17018064e2fbf5288d` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212747/app/run_cases.py` | 1,251 | `36e1f23173dbf7c4e187910e65e1e02c7bcdea963c8f1b4b68425f60eb36c293` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212747/app/shipping.py` | 628 | `693d5db56573f0458c99d8ab00073cb99400133c40d3f3eb5294033aa8029077` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212747/exit_codes.txt` | 63 | `70fa4727448a2aed34514a1696f7b5a9c32c122dd1e4000f4bf8a82b7b7002c9` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212747/results/ai_candidates.stdout.txt` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212747/results/final_cases.stdout.txt` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212747/results/human_cases_cp4.stdout.txt` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212747/sha256_after.txt` | 360 | `b7064f35702a2a91cd55f7e345a79e9a109501cde0e776752f070ea5fa8d1459` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212747/sha256_before.txt` | 356 | `3cccaa6421ff6f042496a9b4fada677c0bfe46b4e6700c71f2f21fc2374d6b71` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212747/suites/ai_candidates.json` | 2,313 | `d526115a176803dca2d3c547072b46af615b4a6b4f2927b6cd11d710e02e2f81` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212747/suites/final_cases.json` | 5,475 | `31714bcb90702751107b21a27cc77d0a7f62d59ef158c6ae415b6ba42e6d1ffd` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212747/suites/human_cases_cp4.json` | 3,068 | `ba685beca4470cdfb4322ff9cd46c4f30df64685958a9449f3f863de0b89cc46` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/ENVIRONMENT.txt` | 1,216 | `bdb0998e2c8efa6a0634f14dbb12102214f1bf9c3557658f0b503a1a79b197ce` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/RUN_ID` | 24 | `cdb307deddce4e4fd2941e6455dd51469045bf89048ebbb8d8e5085df1fce1bd` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/RUN_SUMMARY.md` | 2,442 | `fa4f3e73db58ae1fca4325daf86a7bfc014f6b313a65c76e6c52c188e554d823` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/app/run_cases.py` | 1,251 | `36e1f23173dbf7c4e187910e65e1e02c7bcdea963c8f1b4b68425f60eb36c293` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/app/shipping.py` | 628 | `693d5db56573f0458c99d8ab00073cb99400133c40d3f3eb5294033aa8029077` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/comparacao_cp4.txt` | 910 | `879e24b87e1de20240e3d24f62726a2554621cca6da96dce13fdb3c29e5f6951` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/exit_codes.txt` | 63 | `70fa4727448a2aed34514a1696f7b5a9c32c122dd1e4000f4bf8a82b7b7002c9` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/reproducoes_isoladas.txt` | 1,441 | `9671c0da85b5e59edf6d152b7f96201d9d3aa6afffd4ba701fc1fb4bf14035d2` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/results/ai_candidates.RUN-CP5-20261122-212810.results.json` | 3,753 | `595aaf6927cacf3499ebeda794d8b2ed10b9f40084219eb3d84ea578097445ae` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/results/ai_candidates.stdout.txt` | 3,754 | `36ec8209bc810cb394acb086f55049e570666d98794d6725fe75ef8807556d58` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/results/final_cases.RUN-CP5-20261122-212810.results.json` | 9,252 | `6ad85413bc6ff2b241b21e391b12a7f995c82de47b682d17c63925ab32a4739d` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/results/final_cases.stdout.txt` | 9,253 | `717be52121536dd830f9eeed0384f6350a46817bccd8dfa0e6a35103c22d639b` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/results/human_cases_cp4.RUN-CP5-20261122-212810.results.json` | 5,267 | `23c1a1519419aa766f4790e76a4ce23ec51d2cb803ff8b1649aa767708bdd502` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/results/human_cases_cp4.stdout.txt` | 5,268 | `a59ab90e453288b014213f334d8be39fe1be3b3ed67267780d082750b1259fec` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/sha256_after.txt` | 360 | `b7064f35702a2a91cd55f7e345a79e9a109501cde0e776752f070ea5fa8d1459` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/sha256_before.txt` | 356 | `5276ad6c070727b7e9746b16bc262854abd18d408f1f65f78334bdd4f586a5b1` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/suites/ai_candidates.json` | 2,313 | `d526115a176803dca2d3c547072b46af615b4a6b4f2927b6cd11d710e02e2f81` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/suites/final_cases.json` | 5,475 | `31714bcb90702751107b21a27cc77d0a7f62d59ef158c6ae415b6ba42e6d1ffd` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/suites/human_cases_cp4.json` | 3,068 | `ba685beca4470cdfb4322ff9cd46c4f30df64685958a9449f3f863de0b89cc46` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/t6_comparacao.json` | 2,367 | `86effa9bd61dee793872799d66ae9c53177df2115a6b719708f4213248fbbbd0` |
| `Trabalho_CP5/runs/RUN-CP5-20261122-212810/t6_comparacao.md` | 1,921 | `f5c395322a9b67e20704321ec8e5ecbfad686c59cfb16cfb0187f201a3b02acf` |
| `Trabalho_CP5/tools/analise_t6.py` | 5,757 | `75794c069ccfe2c47bcfd7f35c291dae476194b0c2eea4c8b90e79c9ea18d3c3` |
| `Trabalho_CP5/tools/build_workbook.py` | 18,788 | `642b295d40aac42b4175436d7dadce9ee76ad3633dde0d38294ea3721ce8a61c` |
| `Trabalho_CP5/tools/oracle.py` | 1,506 | `9493b082c1fb0f456104e29b56a8260d8a2a19f53068c1f3f512a2158adac2dc` |
| `Trabalho_CP6/AI_DISCLOSURE.md` | 13,224 | `a522a8cf657769aade8eb79a583c3612cca7be54a846dbbdc13bd737bf45f9e1` |
| `Trabalho_CP6/AUDITORIA_FINAL_CP06.md` | 15,515 | `c0dc8f8ae0ee88de0fe28cdf2e53695a589a3f527f5b3cfdc4227939e2fcc9ce` |
| `Trabalho_CP6/CONFIRMACAO_CONTRIBUICOES_CP06.md` | 3,421 | `8d83882e53c03d22950b986209ba45c52e01bf966fd1f67aab21cd617f3c0cae` |
| `Trabalho_CP6/CP6.md` | 10,159 | `a208d9a9c43ac6c956d2988f1181d1fd6fceef96a418eee330eee9c47fc8c9c3` |
| `Trabalho_CP6/CP6_pendentes.md` | 7,888 | `5d6a1c36cb7dd0300d2661acb0f08bb2c2f82a014590a8446de18449cdddd634` |
| `Trabalho_CP6/DEMO.md` | 7,588 | `a2e3119a9fb3df10b2f65453fb6e5d8179d06dd953251a36c3ea0b3c49248191` |
| `Trabalho_CP6/INSTRUCOES_REPRODUCAO_CRUZADA.md` | 4,862 | `a48a5e5ffe4c9daf5b531f9cb1cf3e81d0d4cdee0c5cdb715c66b00b1da93217` |
| `Trabalho_CP6/Relatorio_CP6.docx` | 21,402 | `93f7a971d4dc3eb9ec3d00af4f9d01b0fc3d9f493519a032ee8ce3aa70e68739` |
| `Trabalho_CP6/Relatorio_CP6.md` | 22,715 | `02acfbf6afae9a059146ba215b4fe5fe532dae473cef070a4760e013804c6936` |
| `Trabalho_CP6/Relatorio_Final_rascunho.md` | 14,632 | `19a102d238d65613571233b6308b4fbea4e1cf369a3060a6f6b203501be58d0c` |
| `Trabalho_CP6/TestResults_T08_CP06.xlsx` | 56,383 | `48b58cca82a540bed8de094a487fc86dd7c425980b16e22401faa50734ddd2eb` |
| `Trabalho_CP6/TestResults_T08_CP06_template.xlsx` | 65,812 | `48b90e587cc4be3ec6c9f6e37fe222f4276ba2e4d88c033c5da6ca0f9a50749b` |
| `Trabalho_CP6/TestResults_T08_Template_alargado.xlsx` | 44,519 | `59b84252125c3df52a38c6fb3c86a3f9e6acc36520b57688f43ad348465f945e` |
| `Trabalho_CP6/ai_log/CP6_prompt_claude_code.md` | 10,159 | `a208d9a9c43ac6c956d2988f1181d1fd6fceef96a418eee330eee9c47fc8c9c3` |
| `Trabalho_CP6/baseline_humana/README.md` | 936 | `246cf4b8d3eda68792f5077f27f6abccafd74ef30a9687363ad1b1bab394eb9e` |
| `Trabalho_CP6/baseline_humana/human_cases.json` | 2,219 | `18d6d52445c09afaef1e8fd8d3509f0bb040d3d32d6e44359aa843ff707d7fca` |
| `Trabalho_CP6/csv_import/LEIA-ME.md` | 3,589 | `d6bcb9aa2420f97644915a866ce5d687b3410e968089c99803829fb7657669cf` |
| `Trabalho_CP6/csv_import/layout_professor/Coverage_ligacoes_A21.csv` | 1,039 | `46a4ee16e23b70f41a61ae95e3a15a45f27248520e4e3dd84da5e9bcfe707b57` |
| `Trabalho_CP6/csv_import/layout_professor/Defects.csv` | 6,213 | `274a02f00617f9024b03606cda2ac094f930f4e2a2985baa360f232556664717` |
| `Trabalho_CP6/csv_import/layout_professor/Executions.csv` | 121,061 | `6a49799ba518c966d73403545306d37275e96ebeab52d3f6a4e350b76dbf5530` |
| `Trabalho_CP6/csv_import/layout_professor/Static_Review.csv` | 2,486 | `ca7a24b0bd63ff0706da86d04c03f791a25e099a31b2e96445d69d24304e40df` |
| `Trabalho_CP6/csv_import/layout_professor/Technique.csv` | 4,157 | `19cbf876e658db50d4808216fbcf58ca2a26be81f03121633a03d1baf151ab4e` |
| `Trabalho_CP6/csv_import/layout_professor/Test_Cases.csv` | 21,505 | `112dc2e0b7f0232a9651c8c5211683d91179aea9931032f33fd40b70a327e430` |
| `Trabalho_CP6/evidence/RELATORIO_AUDITORIA_POS_COMMIT_CP06.md` | 10,602 | `919ebb7f01217da1a9c0622669daf88ab233f031ea5dea646258376587dac2a3` |
| `Trabalho_CP6/evidence/RELATORIO_CORRECOES_CP06.md` | 9,000 | `ed50295aa9bcf0dda8505af84a615c9c53a78bd6d8de44210edb3dff66e10595` |
| `Trabalho_CP6/evidence/VALIDACAO_FINAL_CP06.md` | 11,913 | `09aca3caae95ff646e44f5a6dfa6c8b17858df06ef047fb843f094f9e395c2af` |
| `Trabalho_CP6/evidence/coverage_valores_esperados.txt` | 1,561 | `488a6623df66b744fcb9b946bb712c75a0806170f586357c99341a359be6b5b8` |
| `Trabalho_CP6/evidence/demo_ensaio_20261205.txt` | 2,346 | `ddc89b69ba1d7fd6f85b84220372df73ec1216c54b28b688c2a5ce57fb2eb18d` |
| `Trabalho_CP6/evidence/diff_baseline_final.txt` | 236 | `870de28135876a139447ef60662581b12485d508806b05ef1c5ff91968b314ce` |
| `Trabalho_CP6/evidence/oraculo_gap_cases_cp6.txt` | 2,985 | `5c1f83403451fb954b0533b9cb660c573ed9386d6bbbf38f945784809c7a8e1f` |
| `Trabalho_CP6/evidence/sha256_desenho_congelado.txt` | 266 | `27dbd20b74d28c07a8afadb5a8117367db91aecfcea97394d359b7d6e1c57eb7` |
| `Trabalho_CP6/evidence/verificacao_consistencia.txt` | 3,242 | `8d4a0d0a18a762c1a398dc98376ec5a11e67767c45e508c0fb61f726e98aa4f7` |
| `Trabalho_CP6/gap_cases_cp6.design.json` | 6,743 | `229af60f64b8923ad266f80cf9470ae39a33d5b91e9e9f9012f10167f5f7ec26` |
| `Trabalho_CP6/gap_cases_cp6.json` | 3,497 | `ed992e9e310368fd7b7ccb6598fc01b8e2612308ae53be7f9292815ecb354ef3` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/ENVIRONMENT.txt` | 435 | `42f26d40154fb9c0d8020cc13a4d8677bc3951f857f707641a7a7a6c9a1e876c` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/RUN_ID` | 24 | `c421512b32d4a6b100f76967870bf2c0355bf5354ed14ee51384f577c05ba531` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/RUN_SUMMARY.md` | 3,880 | `7198e7f8c05edbb5351f29f36e8e52556311928239eefe10105c0ece8949da23` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/app/run_cases.py` | 1,251 | `36e1f23173dbf7c4e187910e65e1e02c7bcdea963c8f1b4b68425f60eb36c293` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/app/shipping.py` | 628 | `693d5db56573f0458c99d8ab00073cb99400133c40d3f3eb5294033aa8029077` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/classificacao_fails_gap.txt` | 3,215 | `57b0662fb0c6eb99d62d82fdea63f453e275d035c34137617ac6631f64574882` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/comparacao_cp5.txt` | 251 | `be08d183a116167c3e4df8d2b5fb2bce944ada075c374f88ba0ec85e1b4c23e7` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/exit_codes.txt` | 77 | `cba595dd3dbf5ce2bc3225841d863bcd0be1717b6279217b4dfb14e9a4b18226` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/process/br05.stdout.txt` | 202 | `5d2b87afdfe1aa0860b2b7bedaf0d2214b4b13e4fda21df6aa93861c9ed9479c` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/process/br05_independence.RUN-CP6-20261205-183401.json` | 6,156 | `ccefc7a78c68f684502569db0d8b4e29fb18fafa7a12baf908a533b4f4b064b7` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/process/comparacao_controlos_39_vs_312.md` | 1,287 | `06a0d9cfebb0e4a5ca5a1c1c83b6bd42a6630b9e87d21ca295cbd2a3c0622060` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/process/rob.stdout.txt` | 423 | `7fbdbc18c34166570dc676d8d6d6274e118f0fb1cc3f0b1439a642e1cc6b4d72` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/process/runner_robustness.RUN-CP6-20261205-183401.json` | 1,780 | `46ccce7d7fdf078d22f16c987877ac2e54adbd49ca2587203d2166f4855eba42` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/results/final_cases.RUN-CP6-20261205-183401.results.json` | 9,252 | `6ad85413bc6ff2b241b21e391b12a7f995c82de47b682d17c63925ab32a4739d` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/results/final_cases.stdout.txt` | 9,253 | `717be52121536dd830f9eeed0384f6350a46817bccd8dfa0e6a35103c22d639b` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/results/gap_cases_cp6.RUN-CP6-20261205-183401.results.json` | 5,987 | `98b92475803216c022065dbaf68e579ac63648401e63bd0acc08a2ec01a3d79e` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/results/gap_cases_cp6.stdout.txt` | 5,988 | `51fd07997963a31682bf44afde0a5fb8a08a772fc19c891ad515142f87e2a807` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/sha256_after.txt` | 360 | `b7064f35702a2a91cd55f7e345a79e9a109501cde0e776752f070ea5fa8d1459` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/sha256_before.txt` | 356 | `5276ad6c070727b7e9746b16bc262854abd18d408f1f65f78334bdd4f586a5b1` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/suites/final_cases.json` | 5,475 | `31714bcb90702751107b21a27cc77d0a7f62d59ef158c6ae415b6ba42e6d1ffd` |
| `Trabalho_CP6/runs/RUN-CP6-20261205-183401/suites/gap_cases_cp6.json` | 3,497 | `ed992e9e310368fd7b7ccb6598fc01b8e2612308ae53be7f9292815ecb354ef3` |
| `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/ENVIRONMENT.txt` | 666 | `e6c0216d3b52613f2056653fb76828702654308f09dfdbbd6603ee65002a62b3` |
| `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/RUN_ID` | 28 | `49d74120a47eb2cddc03d257f263d2f5725eafeb6fff390fc7d493f36d045407` |
| `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/RUN_SUMMARY.md` | 2,875 | `de0066a79915ca39c2cf9add97a886e598f64ccfaec279a725fe2efa34658f51` |
| `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/app/run_cases.py` | 1,251 | `36e1f23173dbf7c4e187910e65e1e02c7bcdea963c8f1b4b68425f60eb36c293` |
| `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/app/shipping.py` | 628 | `693d5db56573f0458c99d8ab00073cb99400133c40d3f3eb5294033aa8029077` |
| `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/comparacao_run_eduardo.txt` | 313 | `a8c0f6e5d36c16f7db93f5140d4e6ae1ae3b718cd65a18c3779616fa637d2492` |
| `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/exit_codes.txt` | 30 | `f3140652fe8dd5baa574b54287d00f9bfb004222b7fe43edd3d5206ecdefd8b4` |
| `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/results/final_cases.RUN-CP6-RUI-20261209-095500.results.json` | 9,256 | `d00f1858342312e2e1358348069a4f1229f2631f79383ab93142473c22f905fe` |
| `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/results/final_cases.stdout.txt` | 9,257 | `e8d49091dce018d825ea8dba6bf8bbc0dcf48a3e596b1482168b286219c60747` |
| `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/results/gap_cases_cp6.RUN-CP6-RUI-20261209-095500.results.json` | 5,991 | `06945b80e010afcc37fe65c2745f18fdc897ab346a08d26eae6c28727ffd735e` |
| `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/results/gap_cases_cp6.stdout.txt` | 5,992 | `ce79ee78b8f0c6037a8efbe14676f2fc08873638ea5bec034ce99309fd0942e9` |
| `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/sha256_after.txt` | 468 | `f886d2912b3b9a72c4b4a496130c7d3c393a093dc3bacf28e78d525fe9b6dbf7` |
| `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/sha256_before.txt` | 468 | `f886d2912b3b9a72c4b4a496130c7d3c393a093dc3bacf28e78d525fe9b6dbf7` |
| `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/suites/final_cases.json` | 5,475 | `31714bcb90702751107b21a27cc77d0a7f62d59ef158c6ae415b6ba42e6d1ffd` |
| `Trabalho_CP6/runs/RUN-CP6-RUI-20261209-095500/suites/gap_cases_cp6.json` | 3,497 | `ed992e9e310368fd7b7ccb6598fc01b8e2612308ae53be7f9292815ecb354ef3` |
| `Trabalho_CP6/tools/README_CP6_tools.md` | 2,808 | `d997ce4293aae65a76b50a8aba853434ad28cb3cfaeac0d431ba1864c4f711f2` |
| `Trabalho_CP6/tools/alargar_template_cp6.py` | 8,250 | `7d4d2c9fe2891a92d4ace8212220c237078fb044892d3f1804381a4898b10465` |
| `Trabalho_CP6/tools/build_workbook_cp6.py` | 17,406 | `945e962e5d0f5868062d7d5ba9d33edbc0c131d94f074a23c6820a61c7fa671d` |
| `Trabalho_CP6/tools/demo.sh` | 3,015 | `5f97b7f70f73a096f8b8e9110024f83baa55163057d648b83da06f66b25d69f0` |
| `Trabalho_CP6/tools/preencher_template_cp6.py` | 4,277 | `76641ae982371f323a04f369909e9f0b76fd3a7a583393a961d906f11de3abc1` |
| `Trabalho_CP6/tools/runner_robustness_cp6.py` | 2,482 | `8f6c0b5c43ced610c585c4a3a90530ab181decdb4cb980a3671d960ecaaac176` |
| `Trabalho_CP6/tools/verificacao_consistencia.py` | 5,854 | `5c78ffaa77c80da04af2cc8e591d44bdd669cf83ccc4c911b302f3b84e569aa7` |
| `Trabalho_CP6/tools/verify_br05_independence_cp6.diff` | 337 | `562eb74b5a1e3830df8e8113df4c916a798459fcde86c611f6b661aa3149fb02` |
| `Trabalho_CP6/tools/verify_br05_independence_cp6.py` | 10,481 | `dddfcc670dff31390986f1085c97d85900c2527b3ffbf2852a440ffac9b394b9` |
| `Trabalho_CP6/validacao_gap_cases.md` | 5,239 | `2196d43eed1ef1ae0eeec82cff2caba197699801c3a653d6ab613ebf937ae85d` |

---

## 4. Procedimento de Fecho (Apenas Após Resolução dos Bloqueios)

O pacote ZIP final e o respetivo `.sha256` só devem ser gerados após o fecho das pendências bloqueantes (ou autorização expressa do grupo) e do futuro commit de fecho autorizado:
1. Regenerar este inventário SHA-256 sobre o commit final fechado (incluindo o `.docx` final de 4–6 páginas validado, as confirmações assinadas e o eventual `RUN-CP6X-*`).
2. Gerar um único arquivo ZIP do grupo contendo estritamente os caminhos da Secção 2 e excluindo todos os artefactos proibidos.
3. Testar a integridade do ZIP (`unzip -t`), listar o conteúdo (`unzip -l`) e confirmar ausência de artefactos excluídos.
4. Calcular o SHA-256 do ZIP, criar o ficheiro `.sha256` externo, recalcular e confirmar correspondência exata.
5. Emitir a versão definitiva do manifesto com o nome, dimensão em bytes e SHA-256 reais do ZIP final.
