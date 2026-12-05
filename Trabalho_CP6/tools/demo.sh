#!/usr/bin/env bash
# Demonstração CP06 — Grupo 5. Cria uma cópia limpa de app/ numa pasta temporária e corre os casos um a um.
# Não escreve na baseline: lê shipping.py e run_cases.py de TVSI_T08_Students_B1.0/app e copia-os.
# Uso (na raiz do repositório):  bash Trabalho_CP6/tools/demo.sh [PYTHON]
#   PYTHON por omissão: /opt/homebrew/bin/python3.12 (tem de ser 3.10+)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
PY="${1:-/opt/homebrew/bin/python3.12}"
BASE="$ROOT/TVSI_T08_Students_B1.0/app"
"$PY" -c 'import sys; assert sys.version_info >= (3, 10), "Python 3.10+ necessário (BR-06)"' || { echo "BLOCKED: Python 3.10+ indisponível"; exit 3; }

DEMO="$(mktemp -d "${TMPDIR:-/tmp}/t08_demo.XXXXXX")"
cp "$BASE/shipping.py" "$BASE/run_cases.py" "$DEMO/"
echo "Cópia limpa em: $DEMO"
echo "Python: $("$PY" --version) · SHA-256 shipping.py: $(shasum -a 256 "$DEMO/shipping.py" | cut -c1-12)"
echo

run_case () {  # $1=quem $2=id $3=input JSON $4=expected JSON $5=nota
  local f="$DEMO/demo_${2%% *}_$RANDOM.json"
  printf '[{"id": "%s", "input": %s, "expected": %s}]\n' "$2" "$3" "$4" > "$f"
  echo "=== $1 — $2 — $5"
  echo "input:    $3"
  echo "esperado: $4"
  ( cd "$DEMO" && "$PY" -E -s run_cases.py "$(basename "$f")" > /dev/null ) && ec=0 || ec=$?
  "$PY" -E -s -c 'import json,sys; r=json.load(open(sys.argv[1]))["results"][0]; print("observado:", json.dumps(r["actual"]), "| veredicto:", r["verdict"])' "${f%.json}.results.json"
  echo "exit code do runner: $ec"
  echo
  if [ -t 0 ]; then read -r -p "[Enter para continuar]" _; echo; fi
}

run_case "Eduardo"  "H-07" '{"weight": 20000, "zone": "LOCAL", "express": false}' '{"status": "OK", "fee": 12}' "DEF-01 (BR-01, BR-02): 12 €"
run_case "Rui"      "H-03" '{"weight": 1000, "zone": "LOCAL", "express": false}'  '{"status": "OK", "fee": 5}'  "DEF-02 (BR-02): 5 €"
run_case "Beatriz"  "H-10" '{"weight": 500, "zone": "REMOTE", "express": false}'  '{"status": "OK", "fee": 9}'  "DEF-03 (BR-02, BR-03): 5 € + 4 € = 9 €"
run_case "Érica"    "H-14" '{"weight": 5001, "zone": "REMOTE", "express": true}'  '{"status": "UNAVAILABLE", "fee": null}' "DEF-04 (BR-04, BR-05)"
run_case "Érica"    "AI-09 (expectativa da IA)" '{"weight": 6000, "zone": "REMOTE", "express": true}' '{"status": "OK", "fee": 22}' "DATA-03: expectativa errada da IA"
run_case "Érica"    "F-19 (AI-09 revisto)"      '{"weight": 6000, "zone": "REMOTE", "express": true}' '{"status": "UNAVAILABLE", "fee": null}' "DEF-04 com o oráculo das BR"

echo "=== Sequência T08: candidatos IA com falso PASS (expectativas da IA, não do grupo)"
run_case "Todos" "AI-05 (expectativa da IA)" '{"weight": 500, "zone": "REMOTE", "express": false}' '{"status": "OK", "fee": 4}' "DATA-01: PASS enganador; BR dá 5 € + 4 € = 9 €"
run_case "Todos" "AI-06 (expectativa da IA)" '{"weight": 1000, "zone": "LOCAL", "express": false}' '{"status": "OK", "fee": 8}' "DATA-02: PASS enganador; BR dá 5 €"

echo "Ficheiros desta demo (pode apagar-se): $DEMO"
