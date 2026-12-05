"""Cria uma cópia alargada do template do docente e CSV no layout exato do docente (CP06).

- Lê TVSI_T08_Students_B1.0/TestResults_T08_Template.xlsx só para leitura (nunca o grava).
- Grava Trabalho_CP6/TestResults_T08_Template_alargado.xlsx: tabelas, validações, formatação condicional,
  estilos e fórmulas de Coverage alargados de 84/120 para MAXR (300); conteúdo do docente intacto.
- Gera Trabalho_CP6/csv_import/layout_professor/*.csv a partir de TestResults_T08_CP06.xlsx,
  com as colunas na ordem do template (Executions: 9 colunas) e prioridades High/Medium/Low.
- Teste: importa os CSV numa cópia temporária, simula as fórmulas de Coverage e compara com
  evidence/coverage_valores_esperados.txt.
Uso: /usr/bin/python3 Trabalho_CP6/tools/alargar_template_cp6.py
"""
import copy
import csv
import os
import re
import sys
import tempfile

import openpyxl
from openpyxl.worksheet.cell_range import MultiCellRange

HERE = os.path.dirname(os.path.abspath(__file__))
CP6 = os.path.dirname(HERE)
ROOT = os.path.dirname(CP6)
SRC = os.path.join(ROOT, "TVSI_T08_Students_B1.0", "TestResults_T08_Template.xlsx")
DST = os.path.join(CP6, "TestResults_T08_Template_alargado.xlsx")
CP06 = os.path.join(CP6, "TestResults_T08_CP06.xlsx")
OUT = os.path.join(CP6, "csv_import", "layout_professor")
MAXR = 300
PRIO = {"Crítica": "High", "Critica": "High", "Alta": "High", "Média": "Medium", "Media": "Medium", "Baixa": "Low"}


def copy_style(src, dst):
    dst.font, dst.fill, dst.border = copy.copy(src.font), copy.copy(src.fill), copy.copy(src.border)
    dst.alignment, dst.number_format, dst.protection = copy.copy(src.alignment), src.number_format, copy.copy(src.protection)


def extend_rows(ws, model_row, first_new, ncol):
    for r in range(first_new, MAXR + 1):
        for c in range(1, ncol + 1):
            copy_style(ws.cell(model_row, c), ws.cell(r, c))
        if ws.row_dimensions[model_row].height:
            ws.row_dimensions[r].height = ws.row_dimensions[model_row].height


def widen(ref_text, old_last, new_last):
    return re.sub(rf"\$?([A-Z]+)\$?{old_last}\b", lambda m: m.group(0).replace(str(old_last), str(new_last)), ref_text)


def build_template():
    wb = openpyxl.load_workbook(SRC)
    # Test Cases / Executions: tabela, validação, formatação condicional, estilos
    for name, tname, ncol in (("Test Cases", "TestCasesTable", 9), ("Executions", "ExecutionsTable", 9)):
        ws = wb[name]
        t = ws.tables[tname]
        t.ref = f"A4:{t.ref.split(':')[1].rstrip('0123456789')}{MAXR}"
        if t.autoFilter is not None:
            t.autoFilter.ref = t.ref
        for dv in ws.data_validations.dataValidation:
            dv.sqref = MultiCellRange(widen(str(dv.sqref), 84, MAXR))
        old = ws.conditional_formatting
        rules = [(str(cf.sqref), list(cf.rules)) for cf in old]
        ws.conditional_formatting = type(old)()
        for rng, rs in rules:
            for rule in rs:
                ws.conditional_formatting.add(widen(rng, 84, MAXR), rule)
        extend_rows(ws, 84, 85, ncol)
    # Coverage: fórmulas do resumo e das linhas de ligação
    cov = wb["Coverage"]
    for r in range(5, 13):
        for c in (3, 4):
            cov.cell(r, c).value = cov.cell(r, c).value.replace("$120", f"${MAXR}")
    model = {c: cov.cell(120, c).value for c in (3, 4, 5)}
    for r in range(21, MAXR + 1):
        for c in (3, 4, 5):
            f = model[c].replace("$84", f"${MAXR}")
            f = re.sub(r"(?<![$A-Z])([A-E])120\b", rf"\g<1>{r}", f)
            cov.cell(r, c).value = f
    extend_rows(cov, 120, 121, 5)
    cov.cell(17, 1).value = (f"Capacity: 80 cases / 80 runs / 100 links. Extend tables AND formula ranges for more rows. "
                             f"[Grupo 5, CP06: tabelas e fórmulas alargadas para {MAXR - 4} cases / {MAXR - 4} runs / {MAXR - 20} links]")
    wb.save(DST)
    return DST


def cp06_rows(sheet, ncol):
    ws = openpyxl.load_workbook(CP06)[sheet]
    out = []
    for i in range(5, ws.max_row + 1):
        v = [ws.cell(i, c).value for c in range(1, ncol + 1)]
        if any(x not in (None, "") for x in v):
            out.append(["" if x is None else x for x in v])
    return out


def build_csvs(tpl):
    os.makedirs(OUT, exist_ok=True)
    hdr = {s: [tpl[s].cell(4, c).value for c in range(1, n + 1)]
           for s, n in (("Test Cases", 9), ("Executions", 9), ("Defects", 9), ("Static Review", 6), ("Technique", 8))}
    data = {}
    tc = cp06_rows("Test Cases", 9)
    for r in tc:
        r[8] = PRIO.get(r[8], r[8])
    data["Test Cases"] = tc
    ex = []
    # CP06: A RunID, B TestID, C Req, D Date/env, E Expected, F Actual, G Verdict, H Evidence, I Defect, J Tester, K Notes
    for a, b, c, d, e, f, g, h, i, j, k in cp06_rows("Executions", 11):
        notes = f"{j} | Req: {c} | Expected: {e}" if c or e else str(j)
        ex.append([a, b, d, f, k, notes, g, h, i])
    data["Executions"] = ex
    data["Defects"] = cp06_rows("Defects", 9)
    data["Static Review"] = cp06_rows("Static Review", 6)
    data["Technique"] = cp06_rows("Technique", 8)
    cov = openpyxl.load_workbook(CP06)["Coverage"]
    links = [[cov.cell(i, 1).value, cov.cell(i, 2).value] for i in range(21, MAXR + 1) if cov.cell(i, 1).value]
    files = {}
    for s, rows in data.items():
        fn = os.path.join(OUT, s.replace(" ", "_") + ".csv")
        with open(fn, "w", encoding="utf-8-sig", newline="") as fh:
            csv.writer(fh, delimiter=";").writerows([hdr[s]] + rows)
        files[s] = (fn, len(rows))
    fn = os.path.join(OUT, "Coverage_ligacoes_A21.csv")
    with open(fn, "w", encoding="utf-8-sig", newline="") as fh:
        csv.writer(fh, delimiter=";").writerows([["Requirement ID", "Test ID"]] + links)
    files["Coverage"] = (fn, len(links))
    return data, links, files


def test_import(data, links):
    """Importa os dados na cópia alargada (em memória/temporário) e simula as fórmulas de Coverage."""
    wb = openpyxl.load_workbook(DST)
    for s, rows in data.items():
        ws = wb[s]
        for k, row in enumerate(rows, 5):
            for c, v in enumerate(row, 1):
                ws.cell(k, c, v)
    for k, (a, b) in enumerate(links, 21):
        wb["Coverage"].cell(k, 1, a)
        wb["Coverage"].cell(k, 2, b)
    tmp = os.path.join(tempfile.mkdtemp(), "teste_import.xlsx")
    wb.save(tmp)
    wb = openpyxl.load_workbook(tmp)
    # verificações de estrutura
    cov = wb["Coverage"]
    assert "$300" in cov["C5"].value and "$300" in cov["C300"].value and "C300" not in cov["C299"].value
    assert wb["Executions"].tables["ExecutionsTable"].ref == "A4:I300"
    sys.path.insert(0, HERE)
    import build_workbook_cp6 as bw  # reutiliza a simulação literal das fórmulas
    reqs = [cov.cell(i, 1).value for i in range(5, 13)]
    tcids = [wb["Test Cases"].cell(i, 1).value for i in range(5, MAXR + 1)]
    exrows = [(wb["Executions"].cell(i, 2).value, wb["Executions"].cell(i, 7).value) for i in range(5, MAXR + 1)]
    seen, res = [], {}
    for a, b in links:
        seen.append((a, b))
        c = int(reqs.count(a) == 1 and tcids.count(b) == 1 and seen.count((a, b)) == 1)
        d = int(c and any(t == b and v in ("PASS", "FAIL") for t, v in exrows))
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
    bad_prio = [r[0] for r in data["Test Cases"] if r[8] not in ("High", "Medium", "Low")]
    print("Prioridades fora da lista High/Medium/Low:", bad_prio or "nenhuma")
    print("Teste de importação:", "COINCIDE com coverage_valores_esperados.txt" if ok and not bad_prio else "NÃO COINCIDE")
    del bw
    return ok


if __name__ == "__main__":
    build_template()
    tpl = openpyxl.load_workbook(DST)
    data, links, files = build_csvs(tpl)
    print("Template alargado:", DST)
    for s, (fn, n) in files.items():
        print(f"  {os.path.relpath(fn, ROOT)}: {n} linhas")
    test_import(data, links)
