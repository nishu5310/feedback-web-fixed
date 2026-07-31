"""
=========================================================
GITM Feedback Automation System

reader.py

Excel Reader Module

Author : Nishant Khatri
=========================================================
"""

from pathlib import Path
from openpyxl import load_workbook
from openpyxl.cell.cell import MergedCell

from logger import info, error


class ExcelReader:

    def __init__(self):

        self.workbook = None
        self.file = None

    # =========================================================

    def open(self, file_path):

        self.file = Path(file_path)

        self.workbook = load_workbook(
            file_path,
            data_only=False
        )

        info(f"Workbook Opened : {self.file.name}")

    # =========================================================

    def close(self):

        if self.workbook:

            self.workbook.close()

            self.workbook = None

    # =========================================================

    def sheet_names(self):

        return self.workbook.sheetnames

    # =========================================================

    def sheet(self, sheet_name):

        return self.workbook[sheet_name]

    # =========================================================

    def workbook_information(self):

        return {

            "file": self.file.name,

            "path": str(self.file),

            "sheet_count": len(self.workbook.sheetnames),

            "sheet_names": self.workbook.sheetnames

        }

    # =========================================================

    def dimensions(self, sheet_name):

        ws = self.sheet(sheet_name)

        return {

            "rows": ws.max_row,

            "columns": ws.max_column

        }

    # =========================================================

    def read_cell(self, sheet_name, cell):

        ws = self.sheet(sheet_name)

        return ws[cell].value

    # =========================================================

    def read_row(self, sheet_name, row):

        ws = self.sheet(sheet_name)

        values = []

        for cell in ws[row]:

            values.append(cell.value)

        return values

    # =========================================================

    def read_column(self, sheet_name, column):

        ws = self.sheet(sheet_name)

        values = []

        for cell in ws[column]:

            values.append(cell.value)

        return values

    # =========================================================

    def read_sheet(self, sheet_name):

        ws = self.sheet(sheet_name)

        data = []

        for row in ws.iter_rows(values_only=True):

            data.append(list(row))

        return data

    # =========================================================

    def read_all(self):

        workbook = {}

        for sheet in self.sheet_names():

            workbook[sheet] = self.read_sheet(sheet)

        return workbook

    # =========================================================

    def merged_ranges(self, sheet_name):

        ws = self.sheet(sheet_name)

        return list(ws.merged_cells.ranges)

    # =========================================================

    def is_merged(self, sheet_name, cell):

        ws = self.sheet(sheet_name)

        return isinstance(ws[cell], MergedCell)

    # =========================================================

    def find(self, sheet_name, keyword):

        ws = self.sheet(sheet_name)

        keyword = str(keyword).lower()

        results = []

        for row in ws.iter_rows():

            for cell in row:

                if cell.value is None:

                    continue

                if keyword in str(cell.value).lower():

                    results.append({

                        "cell": cell.coordinate,

                        "value": cell.value

                    })

        return results

    # =========================================================

    def used_range(self, sheet_name):

        ws = self.sheet(sheet_name)

        return (

            ws.min_row,

            ws.max_row,

            ws.min_column,

            ws.max_column

        )

    # =========================================================

    def detect_table(self, sheet_name):

        """
        Simple student table detector
        """

        ws = self.sheet(sheet_name)

        headers = [

            "roll",

            "roll no",

            "roll number",

            "student",

            "student name",

            "name"

        ]

        for row in ws.iter_rows():

            for cell in row:

                if cell.value is None:

                    continue

                value = str(cell.value).lower()

                for header in headers:

                    if header == value:

                        return {

                            "start_cell": cell.coordinate,

                            "row": cell.row,

                            "column": cell.column

                        }

        return None

    # =========================================================

    def print_summary(self):

        print()

        print("=" * 45)

        print("Workbook Summary")

        print("=" * 45)

        print("File :", self.file.name)

        print()

        for sheet in self.sheet_names():

            dim = self.dimensions(sheet)

            print(

                sheet,

                "Rows:",

                dim["rows"],

                "Cols:",

                dim["columns"]

            )

        print("=" * 45)


reader = ExcelReader()


if __name__ == "__main__":

    path = input("Excel File : ")

    reader.open(path)

    reader.print_summary()

    reader.close()