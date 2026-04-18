import openpyxl
from openpyxl.styles import PatternFill




def get_rowcount(file,sheetname):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetname]
    return sheet.max_row


def get_columncount(file,sheetname):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetname]
    return sheet.max_column

def read_exl(file,sheetname,row_num,column_num):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetname]
    return sheet.cell(row_num,column_num).value



def write_exl(file,sheetname,row_num,column_num,data):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetname]
    sheet.cell(row_num,column_num).value = data
    workbook.save(file)

def fill_green_color(file,sheetname,column_num,row_num):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetname]
    green = PatternFill(start_color='60b212',
                        end_color ='60b212',
                        fill_type='solid')
    sheet.cell(row_num,column_num).fill=green
    workbook.save(file)


def fill_red_color(file,sheetname,column_num,row_num):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetname]
    red = PatternFill(start_color='ff0000',
                        end_color ='ff0000',
                        fill_type='solid')
    sheet.cell(row_num,column_num).fill=red
    workbook.save(file)

