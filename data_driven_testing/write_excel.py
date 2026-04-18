import openpyxl
from openpyxl.writer.excel import save_workbook

file = r"C:\Users\prasu\PycharmProjects\PythonProject2\data_driven_testing.xlsx"   ## r is raw string

workbook = openpyxl.load_workbook(file)
sheet = workbook["Sheet1"]


col = sheet.max_column
row = sheet.max_row

for r in range(1,5):
    for c in range(1,7):
        sheet.cell(row=r,column=c).value="cinema"

workbook.save(file)