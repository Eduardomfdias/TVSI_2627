# Cobertura requisito–teste

| Requisito | Ligações | Testes |
|:--|--:|:--|
| R01 | 24 | H-ENV, H-02, H-03, H-07, H-08, H-09, H-15, H-16, F-20, F-21, F-22, F-23, F-25, F-26, F-27, F-31, F-32, F-33, F-34, F-35, F-40, F-43, F-44, F-45 |
| R02 | 25 | H-ENV, H-01, H-02, H-03, H-04, H-05, H-06, H-07, H-10, H-11, H-12, H-13, F-17, F-18, F-24, F-28, F-29, F-36, F-37, F-38, F-39, F-40, F-41, F-42, F-45 |
| R03 | 17 | H-01, H-10, H-11, H-12, H-13, F-17, F-18, F-24, F-28, F-29, F-36, F-37, F-38, F-39, F-40, F-41, F-42 |
| R04 | 12 | H-13, H-14, F-19, F-21, F-30, F-41, F-42, F-43, F-46, F-47, F-48, F-49 |
| R05 | 7 | F-21, F-43, F-44, P-BR05-01, P-BR05-02, P-BR05-03, P-BR05-04 |
| R06 | 5 | P-ROB-01, P-ROB-02, P-ROB-03, P-ROB-04, P-ROB-05 |
| R07 | 5 | P-ROB-01, P-ROB-02, P-ROB-03, P-ROB-04, P-ROB-05 |

# Limitações e riscos residuais

O risco residual mais grave é o DEF-03, seguido do DEF-04 e do DEF-01. As limitações são as seguintes. Os quatro defeitos continuam abertos. Tipos que o JSON não representa (`float` não finitos, tuplos) não foram testados. A indisponibilidade em REMOTE foi exercitada em pontos isolados. Os controlos de independência usam entradas fixas. As execuções oficiais correram numa única máquina; os 49 casos das suites final e de lacunas foram também corridos por outro membro do grupo, noutra máquina. O grupo leu `shipping.py` no CP02, contra o charter; essa leitura não serviu de oráculo, mas influenciou a escolha do F-46 e do F-47, e por isso acrescentámos os pontos neutros F-48 e F-49.

