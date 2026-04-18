import openpyxl

file = "C:\\Users\\prasu\\PycharmProjects\\PythonProject2\\data_driven_testing.xlsx"

workbook =openpyxl.load_workbook(file)
sheet1 = workbook["Sheet1"]

row = sheet1.max_row
col = sheet1.max_column

for r in range(1,row+1):
    for c in range(1,col+1):
        print(sheet1.cell(r,c).value,end='    ')
    print()