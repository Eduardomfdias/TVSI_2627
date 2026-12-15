#!/usr/bin/env bash
# Executa as quatro suites numa cópia temporária. Uso: bash reproduzir.sh [python]
ROOT="$(cd "$(dirname "$0")" && pwd)"; PY="${1:-python3}"
"$PY" -c 'import sys; sys.exit(sys.version_info < (3, 10))' || { echo "BLOCKED: Python 3.10+ necessário"; exit 3; }
T="$(mktemp -d)"; D="$ROOT/03_Charter_e_Desenho"
cp "$ROOT/app/shipping.py" "$ROOT/app/run_cases.py" "$ROOT/app/ai_candidates.json" "$T/"
cp "$D/human_cases_H01-H16_congelada.json" "$T/humana.json"
cp "$D/final_cases.json" "$D/gap_cases_F31-F49.json" "$T/"
cd "$T"
for s in humana ai_candidates final_cases gap_cases_F31-F49; do
  "$PY" -B run_cases.py "$s.json" >/dev/null; code=$?
  "$PY" -c 'import json,sys; r=json.load(open(sys.argv[1]))["results"]; p=sum(x["verdict"]=="PASS" for x in r); print(f"{sys.argv[2]}: {len(r)} casos, {p} PASS, {len(r)-p} FAIL, exit {sys.argv[3]}")' "$s.results.json" "$s" "$code"
done
echo "Resultados em: $T"
