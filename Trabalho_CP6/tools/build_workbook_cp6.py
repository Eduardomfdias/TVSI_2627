"""Constrói Trabalho_CP6/TestResults_T08_CP06.xlsx a partir do workbook do CP05 (só leitura).

Adaptado de Trabalho_CP5/tools/build_workbook.py. Diferenças:
- parte do workbook CP05 (já reparado), não do CP04;
- Test Cases: acrescenta F-48/F-49 e os controlos de processo P-BR05-01..04 e P-ROB-01..05;
- Executions: acrescenta todas as execuções do RUN-CP6 (gap_cases_cp6, final_cases, controlos);
- Defects: acrescenta o suporte do RUN-CP6 aos DEF existentes (não há DEF-05);
- Coverage: acrescenta ligações F-48/F-49 (R04), P-BR05 (R05) e P-ROB (R06, R07); fórmulas intactas;
- Technique: linha de redundância/caracterização para F-48/F-49;
- grava evidence/coverage_valores_esperados.txt com a simulação literal das fórmulas.
Idempotente: corre sempre a partir do CP05. Uso: /usr/bin/python3 build_workbook_cp6.py
"""
import glob
import json
import os
import re
import sys

import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
CP6 = os.path.dirname(HERE)
ROOT = os.path.dirname(CP6)
sys.path.insert(0, os.path.join(ROOT, "Trabalho_CP5", "tools"))
from analise_t6 import symptom  # noqa: E402
from oracle import oracle  # noqa: E402

SRC = os.path.join(ROOT, "Trabalho_CP5", "TestResults_T08_CP05.xlsx")
DST = os.path.join(CP6, "TestResults_T08_CP06.xlsx")
MAXR = 300
TESTER = "Eduardo Dias (Exec: sessão Claude Code a pedido de Eduardo Dias)"
TESTER_GAP = "Eduardo Dias (Exec: sessão Claude Code a pedido de Eduardo Dias; Val. expectativas: Rui, 05-12-2026)"


def j(x):
    return json.dumps(x, ensure_ascii=False)


def last_row(ws, col=1, start=5):
    r = start - 1
    for i in range(start, ws.max_row + 1):
        if ws.cell(i, col).value not in (None, ""):
            r = i
    return r


def run_dir():
    ds = [d for d in sorted(glob.glob(os.path.join(CP6, "runs", "RUN-CP6-*"))) if not os.path.exists(os.path.join(d, "ABORTED.md"))]
    assert len(ds) == 1, ds
    return ds[0]


PROC_TC = [
    ("P-BR05-01", "Controlo de processo (BR-05)", "R05: repetibilidade — 10 chamadas idênticas devolvem o mesmo resultado",
     '{"weight": 500, "zone": "LOCAL", "express": false} ×10', '{"status": "OK", "fee": 5} em todas as iterações'),
    ("P-BR05-02", "Controlo de processo (BR-05)", "R05: ausência de estado residual — sequência válido/INVALID/UNAVAILABLE intercalada",
     "9 passos (500 LOCAL, -10, 500, 15000 REMOTE express, 500, true, 500, 1001, 500)", "Cada passo igual ao oráculo das BR"),
    ("P-BR05-03", "Controlo de processo (BR-05)", "R05: sem mutações observáveis (inputs, dict devolvido, namespace do módulo)",
     "quote(500, LOCAL, False) e quote(-1, LOCAL, False) repetidos", "Inputs e namespace inalterados; dicts distintos"),
    ("P-BR05-04", "Controlo de processo (BR-05)", "R05: sem efeitos externos delimitados (stdout/stderr, os.environ, ficheiros de app/)",
     "quote() válido, INVALID e UNAVAILABLE", "Sem output, ambiente e ficheiros de app/ inalterados"),
    ("P-ROB-01", "Controlo de processo (runner)", "R06, R07: runner sem argumentos", "python run_cases.py", "Exit code 2 + mensagem de uso"),
    ("P-ROB-02", "Controlo de processo (runner)", "R06, R07: ficheiro inexistente", "python run_cases.py non_existent_file.json", "Exit code 2 + CASE FILE ERROR"),
    ("P-ROB-03", "Controlo de processo (runner)", "R06, R07: JSON malformado", "python run_cases.py rob_malformed.json", "Exit code 2 + CASE FILE ERROR"),
    ("P-ROB-04", "Controlo de processo (runner)", "R06, R07: IDs duplicados (BR-06 exige id único)", "python run_cases.py rob_duplicate.json", "Exit code 2 + CASE FILE ERROR"),
    ("P-ROB-05", "Controlo de processo (runner)", "R06, R07: raiz JSON não é lista", "python run_cases.py rob_notlist.json", "Exit code 2 + CASE FILE ERROR"),
]


def main():
    wb = openpyxl.load_workbook(SRC)
    tc, ex, de, cov, te = (wb[n] for n in ["Test Cases", "Executions", "Defects", "Coverage", "Technique"])
    R = run_dir()
    rid = os.path.basename(R)
    env = open(os.path.join(R, "ENVIRONMENT.txt"), encoding="utf-8").read()
    date = re.search(r"Data: (\S+)", env).group(1)[:10]
    so = re.search(r"SO: (.+)", env).group(1)
    py = re.search(r"Python: (.+)", env).group(1)
    envs = f"{date} / {so}, {py}, T08-B1.0"

    # ---------- Test Cases ----------
    gap = json.load(open(os.path.join(CP6, "gap_cases_cp6.json"), encoding="utf-8"))
    design = {d["id"]: d for d in json.load(open(os.path.join(CP6, "gap_cases_cp6.design.json"), encoding="utf-8"))}
    existing = {tc.cell(i, 1).value for i in range(5, tc.max_row + 1)}
    r = last_row(tc) + 1
    for c in gap:
        if c["id"] in existing:
            continue
        d, i = design[c["id"]], c["input"]
        vals = [c["id"], d["technique"], f"{d['requirements']}: {d['oracle_note']} (CP06, desenhado antes da execução; validado por Rui em 05-12-2026)",
                d["setup"], j(i), f"Executar quote({j(i['weight'])}, {j(i['zone'])}, {j(i['express'])}) via runner (gap_cases_cp6.json)",
                j(c["expected"]), d["side_effects_expected"], d["priority"]]
        for k, v in enumerate(vals, 1):
            tc.cell(r, k, v)
        r += 1
    for pid, tech, obj, inp, exp in PROC_TC:
        if pid in existing:
            continue
        script = "tools/verify_br05_independence_cp6.py" if pid.startswith("P-BR05") else "tools/runner_robustness_cp6.py"
        vals = [pid, tech, obj + " (CP06; reexecução em 3.10+ dos controlos CP04)",
                "Cópia limpa de app/ do run, Python 3.10+, build T08-B1.0", inp, f"Trabalho_CP6/{script}", exp,
                "nenhum ficheiro criado em app/", "Média"]
        for k, v in enumerate(vals, 1):
            tc.cell(r, k, v)
        r += 1

    # ---------- Test Cases: camada de origem (feedback do docente CP02–CP04) ----------
    def camada(tid):
        if tid == "H-ENV":
            return "[Verificação de ambiente; fora da suite desenhada]"
        if re.fullmatch(r"H-(0[1-9]|1[0-6])", tid):
            return "[Camada (a): suite humana original congelada, commit 54ec4d3, 30/10/2026]"
        if re.fullmatch(r"F-(1[7-9]|2\d|30)", tid):
            return "[Camada (b): adição pós-revisão IA, CP03/CP04]"
        if re.fullmatch(r"F-(3\d|4\d)", tid):
            return "[Camada (c): caso de lacuna, CP05/CP06]"
        if tid.startswith("P-"):
            return "[Controlo de processo, CP06]"
        return ""
    for i in range(5, tc.max_row + 1):
        tid = tc.cell(i, 1).value
        if tid and camada(tid) and not str(tc.cell(i, 3).value or "").startswith("["):
            tc.cell(i, 3, f"{camada(tid)} {tc.cell(i, 3).value or ''}".strip())

    # ---------- Static Review: desfecho só pelo texto das BR (sem referências à implementação) ----------
    sr = wb["Static Review"]
    rev = {
        "REV-01": ("Tratar booleanos como tipo inválido para weight, conforme 'excluding booleans'.",
                   "Resolvido pelo texto de BR-01 ('excluding booleans'): True/False → INVALID / null. Testado por H-15. / Eduardo Dias"),
        "REV-02": ("Aceitar em express apenas valores booleanos, conforme 'actual boolean' e 'no trimming/coercion'.",
                   "Resolvido pelo texto de BR-01 ('actual boolean'; 'no trimming/coercion'): 1 ou \"False\" → INVALID / null. Testado por F-20 e F-27. / Rui Carneiro"),
        "REV-03": (None,
                   "Resolvido pelo texto de BR-04 ('At exactly 5000 it is available'): 5000 disponível, 5001 indisponível. Testado por H-13 e H-14. / Érica Moreira"),
        "REV-04": (None,
                   "Resolvido pelo texto de BR-05 (validação antes de disponibilidade): 25000 REMOTE express → INVALID. Testado por F-21 e F-44. / Beatriz Barbosa"),
    }
    for i in range(5, sr.max_row + 1):
        k = sr.cell(i, 1).value
        if k in rev:
            sug, out = rev[k]
            if sug:
                sr.cell(i, 5, sug)
            sr.cell(i, 6, out + " (CP06: reescrito só com o texto das BR; versão anterior no workbook CP05)")

    # ---------- Executions RUN-CP5: operador confirmado a 06-12-2026 (coerente com o workbook entregue no CP05) ----------
    CP5_TESTER = ("Eduardo Dias (Exec: sessão Claude Code na sua máquina; Val: Eduardo Dias, Érica Moreira, Beatriz Barbosa) "
                  "— confirmado em 06-12-2026, igual ao workbook entregue no CP05")
    n_cp5 = 0
    for i in range(5, ex.max_row + 1):
        if str(ex.cell(i, 1).value).startswith("RUN-CP5-20261122-212810/") and str(ex.cell(i, 10).value).startswith("A confirmar"):
            ex.cell(i, 10, CP5_TESTER)
            n_cp5 += 1
    assert n_cp5 == 59, n_cp5
    for i in range(5, de.max_row + 1):
        v = de.cell(i, 9).value
        if isinstance(v, str) and "(tester: a confirmar)" in v:
            de.cell(i, 9, v.replace("(tester: a confirmar)", "(tester: Eduardo Dias, confirmado em 06-12-2026)"))

    # ---------- Executions ----------
    req_by_test = {}
    for i in range(5, ex.max_row + 1):
        tid, req = ex.cell(i, 2).value, ex.cell(i, 3).value
        if tid and req:
            req_by_test.setdefault(tid, req)
    for c in gap:
        req_by_test.setdefault(c["id"], design[c["id"]]["requirements"].replace(",", ", "))
    done = {ex.cell(i, 1).value for i in range(5, ex.max_row + 1)}
    r = last_row(ex) + 1
    support = {}
    for suite in ("gap_cases_cp6", "final_cases"):
        f = os.path.join(R, "results", f"{suite}.{rid}.results.json")
        for k, res in enumerate(json.load(open(f, encoding="utf-8"))["results"], 1):
            run_id = f"{rid}/{suite}/{k:02d}"
            if run_id in done:
                continue
            inp, exp, act = res["input"], res["expected"], res["actual"]
            assert exp == oracle(**inp), res["id"]
            sym = symptom(inp, act)
            assert (res["verdict"] == "FAIL") == bool(sym), res["id"]
            if sym:
                support.setdefault(sym, []).append(res["id"])
            vals = [run_id, res["id"], req_by_test.get(res["id"], "a confirmar"), envs, j(exp), j(act), res["verdict"],
                    os.path.relpath(f, ROOT) + "#" + res["id"], sym or "-",
                    TESTER_GAP if suite == "gap_cases_cp6" else TESTER,
                    "Nenhum efeito lateral observado pelo runner" + (" · regressão CP05: sem divergência" if suite == "final_cases" else "")]
            for col, v in enumerate(vals, 1):
                ex.cell(r, col, v)
            r += 1
    br = json.load(open(os.path.join(R, "process", f"br05_independence.{rid}.json"), encoding="utf-8"))
    rb = json.load(open(os.path.join(R, "process", f"runner_robustness.{rid}.json"), encoding="utf-8"))
    proc = [(f"P-BR05-0{n}", "R05", t["property"], t["verdict"], f"br05_independence.{rid}.json#{t['test_id']}")
            for n, t in enumerate(br["tests"], 1)]
    proc += [(x["id"], "R06, R07", f"exit {x['actual_exit_code']}: {x['stdout']}", x["verdict"], f"runner_robustness.{rid}.json#{x['id']}")
             for x in rb["results"]]
    exp_by = {p[0]: p[4] for p in PROC_TC}
    for k, (pid, req, actual, verdict, ev) in enumerate(proc, 1):
        run_id = f"{rid}/process/{k:02d}"
        if run_id in done:
            continue
        vals = [run_id, pid, req, envs, exp_by[pid], actual if pid.startswith("P-ROB") else f"{actual}: {verdict}", verdict,
                f"Trabalho_CP6/runs/{rid}/process/{ev}", "-", TESTER,
                "Reexecução em 3.10+ do controlo CP04 (3.9.6): mesmo veredicto (process/comparacao_controlos_39_vs_312.md)"]
        for col, v in enumerate(vals, 1):
            ex.cell(r, col, v)
        r += 1

    # ---------- Defects: suporte RUN-CP6 ----------
    extra = {
        "DEF-04": " Delimitação CP06 (black-box): sintoma observado em 5001, 6000, 8000 e 10000 g; 10001, 12500 e 15000 g devolvem UNAVAILABLE (correto); 20000 g fica mascarado por DEF-01.",
    }
    for i in range(5, de.max_row + 1):
        did = de.cell(i, 1).value
        if did in ("DEF-01", "DEF-02", "DEF-03", "DEF-04") and "CP06" not in str(de.cell(i, 2).value):
            ts = ", ".join(support.get(did, [])) or "—"
            de.cell(i, 2, f"{de.cell(i, 2).value} · suporte CP06 ({rid}): {ts}.{extra.get(did, '')}")
            de.cell(i, 9, f"{de.cell(i, 9).value} · Reconfirmed 2026-12-05, {rid} (tester: Eduardo Dias)")
    nr = last_row(de) + 1
    de.cell(nr, 1, "NOTA-03")
    de.cell(nr, 2, "CP06: nenhum defeito novo. Os 9 FAIL de gap_cases_cp6 classificam-se por sintoma em DEF-01, DEF-03 e DEF-04 (não há DEF-05).")
    de.cell(nr, 3, "BR-01..BR-05 / T08-B1.0 / Python 3.12.16")
    de.cell(nr, 4, f"Ver Trabalho_CP6/runs/{rid}/classificacao_fails_gap.txt")
    de.cell(nr, 5, "-")
    de.cell(nr, 6, "-")
    de.cell(nr, 7, f"classificacao_fails_gap.txt ({rid})")
    de.cell(nr, 8, "n/a")
    de.cell(nr, 9, "Informativo")
    t = de.tables["DefectsTable"]
    t.ref = f"A4:I{max(44, nr)}"
    if t.autoFilter is not None:
        t.autoFilter.ref = t.ref

    # ---------- Coverage ----------
    links, lr = set(), 20
    for i in range(21, MAXR + 1):
        if cov.cell(i, 1).value or cov.cell(i, 2).value:
            links.add((cov.cell(i, 1).value, cov.cell(i, 2).value))
            lr = i
    new = [("R04", "F-48"), ("R04", "F-49")]
    new += [("R05", f"P-BR05-0{n}") for n in range(1, 5)]
    new += [(req, f"P-ROB-0{n}") for n in range(1, 6) for req in ("R06", "R07")]
    r = lr + 1
    for req, cid in new:
        if (req, cid) in links:
            continue
        cov.cell(r, 1, req)
        cov.cell(r, 2, cid)
        links.add((req, cid))
        r += 1
    cov.cell(14, 1, str(cov.cell(14, 1).value) + " || CP06: R05 passa a ligar P-BR05-01..04 e R06/R07 ligam P-ROB-01..05 "
             "(controlos de processo executados em Python 3.12.16, RUN-CP6). R08 continua verificado documentalmente (folha Technique, AI_DISCLOSURE).")

    # ---------- Technique ----------
    assert te.cell(55, 1).value is None and str(te.cell(54, 1).value).startswith("Limite")
    te.cell(55, 1, "Nota CP06: na T6, \"duplicados\" conta apenas duplicados dentro da suite IA (AI-10 = AI-01). "
                   "A sobreposição com casos humanos é motivo de rejeição na revisão e não entra nessa métrica.")
    rr = last_row(te, start=57) + 1
    for col, v in enumerate(["F-48 / F-49 (12500 / 15000, REMOTE, express)", "BR-04", "-", '{"status": "UNAVAILABLE", "fee": null}',
                             "Acrescenta (caracterização neutra)", "Pontos interiores escolhidos só pela BR-04 (não múltiplos de 10000), "
                             "antes da execução; ambos PASS, delimitando o sintoma de DEF-04 a ≤10000 g nos pontos observados",
                             "-", f"gap_cases_cp6.{rid}.results.json"], 1):
        te.cell(rr, col, v)

    wb.save(DST)
    wb2 = openpyxl.load_workbook(DST)
    errs = [(ws.title, c.coordinate, c.value) for ws in wb2 for row in ws.iter_rows() for c in row
            if isinstance(c.value, str) and c.value.startswith("#") and c.value.rstrip("!?").upper() in ("#REF", "#VALUE", "#NAME", "#DIV/0", "#N/A")]
    print("Gravado e reaberto sem erro:", DST, "| células com erro:", errs or "nenhuma")
    simulate(wb2)


def simulate(wb):
    """Simulação literal das fórmulas da folha Coverage (C/D/E nas linhas 21..MAXR e resumo 5..12)."""
    cov, tc, ex = wb["Coverage"], wb["Test Cases"], wb["Executions"]
    reqs = [cov.cell(i, 1).value for i in range(5, 13)]
    tcids = [tc.cell(i, 1).value for i in range(5, MAXR + 1)]
    exrows = [(ex.cell(i, 2).value, ex.cell(i, 7).value) for i in range(5, MAXR + 1)]
    seen, rows = [], []
    for i in range(21, MAXR + 1):
        a, b = cov.cell(i, 1).value, cov.cell(i, 2).value
        if not a and not b:
            continue
        seen.append((a, b))
        c = 1 if (a and b and reqs.count(a) == 1 and tcids.count(b) == 1 and seen.count((a, b)) == 1) else 0
        d = 1 if c and any(t == b and v in ("PASS", "FAIL") for t, v in exrows) else 0
        rows.append((a, b, c, d, "Linked" if c else "Check IDs / duplicate"))
    out = ["Valores que a folha Coverage deve mostrar após recálculo (simulação literal das fórmulas em Python, CP06):",
           "Requirement | Designed | Executed | Not executed"]
    tot = [0, 0]
    for q in reqs:
        dz = sum(r[2] for r in rows if r[0] == q)
        dx = sum(r[3] for r in rows if r[0] == q)
        tot[0] += dz
        tot[1] += dx
        out.append(f"{q} | {dz} | {dx} | {dz - dx}")
    bad = [f"{r[0]}-{r[1]}" for r in rows if r[4] != "Linked"]
    nex = [f"{r[0]}-{r[1]}" for r in rows if r[2] and not r[3]]
    out += [f"Ligações 'Check IDs / duplicate': {', '.join(bad) or 'nenhuma'}", "",
            f"Total de ligações desenhadas: {tot[0]}", f"Total de ligações executadas: {tot[1]}",
            f"Total de ligações não executadas: {tot[0] - tot[1]}" + (f" ({', '.join(nex)})" if nex else ""),
            "", "Nota: não há LibreOffice nesta máquina; os valores calculados pelo Excel devem ser confirmados ao abrir o ficheiro",
            "(Fórmulas > Calcular agora) e comparados com esta tabela."]
    p = os.path.join(CP6, "evidence", "coverage_valores_esperados.txt")
    open(p, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out))
    print("Test Cases:", last_row(tc) - 4, "· Execuções:", last_row(ex) - 4)


if __name__ == "__main__":
    main()
