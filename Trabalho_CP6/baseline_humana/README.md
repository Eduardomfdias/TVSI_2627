# Suite humana original congelada (H-01..H-16)

- `human_cases.json` é uma cópia exata de `Trabalho_CP2/human_cases.json`, com 16 casos (H-01..H-16) desenhados só a partir das BR. SHA-256: `18d6d52445c09afaef1e8fd8d3509f0bb040d3d32d6e44359aa843ff707d7fca`.
- Foi congelada no commit `54ec4d3` (30/10/2026), antes da revisão dos candidatos IA (commit `5f9567e`, 08/11/2026), e não mudou desde então (`git diff 54ec4d3 HEAD` vazio).
- O H-ENV (`human_cases_cp4.json`) é a verificação de ambiente do pacote e não faz parte da suite desenhada. Tirando o H-ENV, `human_cases_cp4.json` é igual a este ficheiro.
- Camadas: (a) esta suite H-01..H-16; (b) adições pós-revisão IA F-17..F-30; (c) casos de lacuna F-31..F-49. A comparação T6 usa só a camada (a) contra AI-01..AI-12.
- Execução conforme mais recente: `Trabalho_CP5/runs/RUN-CP5-20261122-212810` (11 PASS / 6 FAIL contando H-ENV; 10 PASS / 6 FAIL em H-01..H-16).
