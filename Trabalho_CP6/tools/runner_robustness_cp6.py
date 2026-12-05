"""P-ROB-01..05 — robustez do runner (exit code 2, BR-07), reexecução CP06 em Python 3.10+.

Reproduz os 5 cenários de Trabalho_CP4/evidence/runner_robustness_evidence.json (CP04, Python 3.9.6,
executados sem script arquivado). Corre run_cases.py como subprocesso dentro da cópia do run.
Uso: python runner_robustness_cp6.py <app_dir_da_copia> <ficheiro_saida.json>
"""
import json, os, subprocess, sys, tempfile

app, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
py = sys.executable
cases = [
    ("P-ROB-01", "Runner invoked without arguments", None, None),
    ("P-ROB-02", "Runner invoked with non-existent file", "non_existent_file.json", None),
    ("P-ROB-03", "Runner invoked with malformed JSON syntax", "rob_malformed.json", "{ malformed: json }"),
    ("P-ROB-04", "Runner invoked with duplicate case IDs", "rob_duplicate.json", json.dumps([
        {"id": "X", "input": {"weight": 500, "zone": "LOCAL", "express": False}, "expected": {"status": "OK", "fee": 5}},
        {"id": "X", "input": {"weight": 500, "zone": "LOCAL", "express": False}, "expected": {"status": "OK", "fee": 5}}])),
    ("P-ROB-05", "Runner invoked with non-list JSON root", "rob_notlist.json", json.dumps({"id": "X"})),
]
res = []
with tempfile.TemporaryDirectory() as tmp:
    for pid, scen, fname, content in cases:
        args = [py, "-E", "-s", os.path.join(app, "run_cases.py")]
        if fname:
            p = os.path.join(tmp, fname)
            if content is not None:
                open(p, "w").write(content)
            args.append(fname)
        before = set(os.listdir(app))
        pr = subprocess.run(args, cwd=tmp, capture_output=True, text=True)
        after = set(os.listdir(app)) - {"__pycache__"}
        res.append({"id": pid, "scenario": scen, "expected_exit_code": 2, "actual_exit_code": pr.returncode,
                    "stdout": pr.stdout.strip(), "stderr": pr.stderr.strip(),
                    "files_created_in_app": sorted(after - before),
                    "verdict": "PASS" if pr.returncode == 2 else "FAIL"})
rep = {"test_suite": "P-ROB-01..05 Runner robustness (exit code 2)", "python": sys.version, "build": "T08-B1.0",
       "results": res, "overall_verdict": "PASS" if all(r["verdict"] == "PASS" for r in res) else "FAIL"}
json.dump(rep, open(out, "w"), indent=2, ensure_ascii=False)
for r in res:
    print(r["id"], r["verdict"], "exit=", r["actual_exit_code"], "|", r["stdout"])
print("overall:", rep["overall_verdict"])
