"""Build a small synthetic unit economics workbook for the model_check demo.

It carries two problems on purpose, so the checks have something to find:
- a business constant (an 18% rate) buried inside a formula instead of on Inputs
- a cached error value in one cell (as a recalculated file would show it)
All numbers are made up.
"""
import sys

import openpyxl


def build(path):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Inputs"
    ws.append(["Item", "Value", "Source", "Status", "Owner"])
    ws.append(["Price per unit", 12.0, "Assumption: demo value", "Assumption", "PM"])
    ws.append(["Units per month", 4000, "Assumption: demo value", "Assumption", "PM"])
    ws.append(["Cost per unit", 7.5, "Assumption: demo value", "Assumption", "Finance"])
    r = wb.create_sheet("Results")
    r.append(["Line", "Value"])
    r.append(["Revenue", "=Inputs!B2*Inputs!B3"])
    r.append(["Cost", "=Inputs!B3*Inputs!B4"])
    r.append(["Overhead", "=B2*0.18"])
    r.append(["Gross margin", "=B2-B3-B4"])
    r.append(["Margin per unit", "#DIV/0!"])
    wb.save(path)
    return path


if __name__ == "__main__":
    print(build(sys.argv[1] if len(sys.argv) > 1 else "out/sample_model.xlsx"))
