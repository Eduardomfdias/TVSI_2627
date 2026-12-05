"""Preenche o template alargado com os CSV de csv_import/layout_professor/ (CP06, adenda 2).

- Lê Trabalho_CP6/TestResults_T08_Template_alargado.xlsx e grava Trabalho_CP6/TestResults_T08_CP06_template.xlsx.
- Escreve só valores: folhas a partir da linha 5; Coverage só colunas A–B a partir da linha 21.
- Verifica que tabelas, validações, formatação condicional e fórmulas ficaram iguais às do template alargado,
  e simula as fórmulas de Coverage contra evidence/coverage_valores_esperados.txt.
Uso: /usr/bin/python3 Trabalho_CP6/tools/preencher_template_cp6.py
"""
import csv
import os
import sys

import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
CP6 = os.path.dirname(HERE)
SRC = os.path.join(CP6, "TestResults_T08_Template_alargado.xlsx")
DST = os.path.join(CP6, "TestResults_T08_CP06_template.xlsx")
CSVD = os.path.join(CP6, "csv_import", "layout_professor")
MAXR = 300
SHEETS = {"Test Cases": "Test_Cases.csv", "Executions": "Executions.csv", "Defects": "Defects.csv",
          "Static Review": "Static_Review.csv", "Technique": "Technique.csv"}


def read_csv(name):
    with open(os.path.join(CSVD, name), encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.reader(fh, delimiter=";"))
    return rows[0], rows[1:]


def structure(wb):
    s = {}
    for ws in wb:
        s[ws.title] = {
            "tables": {k: ws.tables[k].ref for k in ws.tables.keys()},
            "dv": sorted((d.type, d.formula1, str(d.sqref)) for d in ws.data_validations.dataValidation),
            "cf": sorted(str(c.sqref) for c in ws.conditional_formatting),
            "formulas": {c.coordinate: c.value for row in ws.iter_rows() for c in row
                         if isinstance(c.value, str) and c.value.startswith("=")},
            "header": [ws.cell(4, c).value for c in range(1, 12)],
        }
    return s


def main():
    wb = openpyxl.load_workbook(SRC)
    before = structure(wb)
    for sheet, fn in SHEETS.items():
        hdr, rows = read_csv(fn)
        ws = wb[sheet]
        assert hdr == [ws.cell(4, c).value for c in range(1, len(hdr) + 1)], f"cabeçalho diferente em {sheet}"
        assert 5 + len(rows) - 1 <= MAXR, sheet
        for r, row in enumerate(rows, 5):
            for c, v in enumerate(row, 1):
                ws.cell(r, c).value = v if v != "" else None
    _, links = read_csv("Coverage_ligacoes_A21.csv")
    cov = wb["Coverage"]
    for r, (a, b) in enumerate(links, 21):
        cov.cell(r, 1).value, cov.cell(r, 2).value = a, b
    wb.save(DST)

    wb2 = openpyxl.load_workbook(DST)  # abre sem erros
    after = structure(wb2)
    assert before == after, "estrutura/tabelas/validações/fórmulas alteradas"
    print("Gravado e reaberto sem erros:", DST)
    print("Estrutura, tabelas, validações, formatação condicional e fórmulas: iguais ao template alargado")
    for sheet in SHEETS:
        print(f"  {sheet}: {sum(1 for i in range(5, MAXR + 1) if wb2[sheet].cell(i, 1).value)} linhas preenchidas")

    # simulação literal das fórmulas de Coverage
    reqs = [cov.cell(i, 1).value for i in range(5, 13)]
    tcids = [wb2["Test Cases"].cell(i, 1).value for i in range(5, MAXR + 1)]
    exr = [(wb2["Executions"].cell(i, 2).value, wb2["Executions"].cell(i, 7).value) for i in range(5, MAXR + 1)]
    seen, res = [], {}
    for i in range(21, MAXR + 1):
        a, b = wb2["Coverage"].cell(i, 1).value, wb2["Coverage"].cell(i, 2).value
        if not a and not b:
            continue
        seen.append((a, b))
        c = int(bool(a and b) and reqs.count(a) == 1 and tcids.count(b) == 1 and seen.count((a, b)) == 1)
        d = int(c and any(t == b and v in ("PASS", "FAIL") for t, v in exr))
        res.setdefault(a, [0, 0])
        res[a][0] += c
        res[a][1] += d
    esperado = open(os.path.join(CP6, "evidence", "coverage_valores_esperados.txt"), encoding="utf-8").read()
    ok = True
    for q in reqs:
        dz, dx = res.get(q, [0, 0])
        linha = f"{q} | {dz} | {dx} | {dz - dx}"
        ok &= linha in esperado
        print(("OK  " if linha in esperado else "ERR ") + linha)
    print("Coverage simulada:", "COINCIDE com coverage_valores_esperados.txt" if ok else "NÃO COINCIDE")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
