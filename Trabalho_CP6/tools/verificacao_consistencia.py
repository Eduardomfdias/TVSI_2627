"""Verificação de consistência CP06: relatório ↔ .results.json ↔ workbooks ↔ cobertura.

Uso: /usr/bin/python3 Trabalho_CP6/tools/verificacao_consistencia.py  (escreve em evidence/verificacao_consistencia.txt)
"""
import collections
import json
import os
import re

import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
CP6 = os.path.dirname(HERE)
ROOT = os.path.dirname(CP6)
RID = "RUN-CP6-20261205-183401"
RID_RUI = "RUN-CP6-RUI-20261209-095500"
R = os.path.join(CP6, "runs", RID)
R_RUI = os.path.join(CP6, "runs", RID_RUI)
C5 = os.path.join(ROOT, "Trabalho_CP5", "runs", "RUN-CP5-20261122-212810", "results")
out, ok = [], True


def check(cond, msg):
    global ok
    ok &= bool(cond)
    out.append(("OK  " if cond else "ERR ") + msg)


def cnt(p, skip=()):
    rs = [r for r in json.load(open(p, encoding="utf-8"))["results"] if r["id"] not in skip]
    c = collections.Counter(r["verdict"] for r in rs)
    return len(rs), c["PASS"], c["FAIL"]


suites = {
    "humana (a) H-01..H-16 (CP5)": (os.path.join(C5, "human_cases_cp4.RUN-CP5-20261122-212810.results.json"), ("H-ENV",), (16, 10, 6)),
    "humana + H-ENV (CP5)": (os.path.join(C5, "human_cases_cp4.RUN-CP5-20261122-212810.results.json"), (), (17, 11, 6)),
    "IA original (CP5)": (os.path.join(C5, "ai_candidates.RUN-CP5-20261122-212810.results.json"), (), (12, 10, 2)),
    "final (CP6)": (os.path.join(R, "results", f"final_cases.{RID}.results.json"), (), (30, 20, 10)),
    "lacunas F-31..F-49 (CP6)": (os.path.join(R, "results", f"gap_cases_cp6.{RID}.results.json"), (), (19, 10, 9)),
    "final — execução individual Rui (CP6)": (os.path.join(R_RUI, "results", f"final_cases.{RID_RUI}.results.json"), (), (30, 20, 10)),
    "lacunas F-31..F-49 — execução individual Rui (CP6)": (os.path.join(R_RUI, "results", f"gap_cases_cp6.{RID_RUI}.results.json"), (), (19, 10, 9)),
}
for k, (p, skip, exp) in suites.items():
    got = cnt(p, skip)
    check(got == exp, f"{k}: results.json={got} esperado/relatório={exp}")

b = json.load(open(os.path.join(R, "process", f"br05_independence.{RID}.json")))
rb = json.load(open(os.path.join(R, "process", f"runner_robustness.{RID}.json")))
pp = sum(t["verdict"] == "PASS" for t in b["tests"]) + sum(x["verdict"] == "PASS" for x in rb["results"])
check(pp == 9, f"controlos P-BR05/P-ROB: {pp}/9 PASS")

res = {x["id"]: x for f in ("gap_cases_cp6", "final_cases")
       for x in json.load(open(os.path.join(R, "results", f"{f}.{RID}.results.json")))["results"]}
res_rui = {x["id"]: x for f in ("gap_cases_cp6", "final_cases")
           for x in json.load(open(os.path.join(R_RUI, "results", f"{f}.{RID_RUI}.results.json")))["results"]}
for fn, actual_col in (("TestResults_T08_CP06.xlsx", 6), ("TestResults_T08_CP06_template.xlsx", 4)):
    ex = openpyxl.load_workbook(os.path.join(CP6, fn))["Executions"]
    rows = [(ex.cell(i, 1).value, ex.cell(i, 2).value, ex.cell(i, 7).value, ex.cell(i, actual_col).value)
            for i in range(5, 301) if str(ex.cell(i, 1).value).startswith(RID)]
    c = collections.Counter((x[0].split("/")[1], x[2]) for x in rows)
    check(len(rows) == 58 and c[("gap_cases_cp6", "PASS")] == 10 and c[("gap_cases_cp6", "FAIL")] == 9
          and c[("final_cases", "PASS")] == 20 and c[("final_cases", "FAIL")] == 10 and c[("process", "PASS")] == 9,
          f"{fn}: 58 execuções RUN-CP6 com veredictos iguais aos results.json ({dict(c)})")
    mis = [x[1] for x in rows if x[0].split("/")[1] != "process" and json.loads(x[3]) != res[x[1]]["actual"]]
    check(not mis, f"{fn}: outputs observados = results.json (divergências: {mis or 'nenhuma'})")
    rows_rui = [(ex.cell(i, 1).value, ex.cell(i, 2).value, ex.cell(i, 7).value, ex.cell(i, actual_col).value)
                for i in range(5, 301) if str(ex.cell(i, 1).value).startswith(RID_RUI)]
    c_rui = collections.Counter((x[0].split("/")[1], x[2]) for x in rows_rui)
    check(len(rows_rui) == 49 and c_rui[("gap_cases_cp6", "PASS")] == 10 and c_rui[("gap_cases_cp6", "FAIL")] == 9
          and c_rui[("final_cases", "PASS")] == 20 and c_rui[("final_cases", "FAIL")] == 10,
          f"{fn}: 49 execuções RUN-CP6-RUI com veredictos iguais aos results.json ({dict(c_rui)})")
    mis_rui = [x[1] for x in rows_rui if json.loads(x[3]) != res_rui[x[1]]["actual"]]
    check(not mis_rui, f"{fn}: outputs observados RUN-CP6-RUI = results.json (divergências: {mis_rui or 'nenhuma'})")
    allx = [ex.cell(i, 1).value for i in range(5, 301) if ex.cell(i, 1).value]
    check(len(allx) == 234, f"{fn}: total de execuções = {len(allx)} (esperado 234)")

cov = open(os.path.join(CP6, "evidence", "coverage_valores_esperados.txt"), encoding="utf-8").read()
for s in ["R01 | 24 | 24", "R02 | 25 | 25", "R03 | 17 | 17", "R04 | 12 | 12", "R05 | 7 | 7",
          "R06 | 5 | 5", "R07 | 5 | 5", "R08 | 0 | 0", "desenhadas: 95"]:
    check(s in cov, f"cobertura do relatório (§6) presente na simulação: {s}")

rel = open(os.path.join(CP6, "Relatorio_Final_rascunho.md"), encoding="utf-8").read()
corpo = rel.split("<!-- INÍCIO DO CORPO (contagem de palavras) -->")[1].split("<!-- FIM DO CORPO -->")[0]
nw = len(corpo.split())
check(1600 <= nw <= 2000, f"palavras no corpo do relatório: {nw} (limite 1600–2000)")
for frase in ["10 PASS e 6 FAIL", "10 PASS e 2 FAIL", "20 PASS e 10 FAIL", "10 PASS e 9 FAIL", "95 ligações"]:
    check(frase in corpo, f"relatório contém '{frase}'")
check(not re.search(r"usava|off-by-one|linha \d+ do|> ?10000", corpo, re.I), "relatório sem hipóteses de causa no código")

out.append("")
out.append("RESULTADO GLOBAL: " + ("CONSISTENTE" if ok else "INCONSISTENTE"))
txt = "Verificação de consistência CP06 (tools/verificacao_consistencia.py)\n\n" + "\n".join(out) + "\n"
open(os.path.join(CP6, "evidence", "verificacao_consistencia.txt"), "w", encoding="utf-8").write(txt)
print(txt)
