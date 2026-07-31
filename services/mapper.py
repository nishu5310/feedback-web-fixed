"""
==========================================================
GITM Feedback Automation System

mapper.py

Excel Smart Mapping Engine

Author : Nishant Khatri
==========================================================
"""

from openpyxl import load_workbook

from logger import info

# ==========================================================
# Keywords
# ==========================================================

FIELD_KEYWORDS = {

    "faculty": [

        "faculty",

        "teacher",

        "name of faculty",

        "faculty name"

    ],

    "subject": [

        "subject",

        "course",

        "paper"

    ],

    "subject_code": [

        "subject code",

        "course code"

    ],

    "department": [

        "department",

        "branch"

    ],

    "semester": [

        "semester",

        "sem"

    ],

    "section": [

        "section"

    ],

    "session": [

        "session",

        "academic session"

    ],

    "date": [

        "date"

    ],

    "roll": [

        "roll",

        "roll no",

        "roll number"

    ],

    "student_name": [

        "student name",

        "name"

    ]

}


# ==========================================================
# Mapper
# ==========================================================

class ExcelMapper:

    def __init__(self):

        self.mapping = {}

    # ======================================================

    def clear(self):

        self.mapping = {}

    # ======================================================

    def find_keywords(self, worksheet):

        """
        Detect field positions automatically
        """

        self.clear()

        for row in worksheet.iter_rows():

            for cell in row:

                if cell.value is None:

                    continue

                value = str(cell.value).strip().lower()

                for field, keywords in FIELD_KEYWORDS.items():

                    for keyword in keywords:

                        if keyword == value:

                            self.mapping[field] = {

                                "label": cell.coordinate,

                                "value": self.next_cell(cell.coordinate)

                            }

        return self.mapping

    # ======================================================

    def next_cell(self, coordinate):

        """
        Example

        B5

        becomes

        C5

        """

        column = coordinate[0]

        row = coordinate[1:]

        column = chr(ord(column) + 1)

        return f"{column}{row}"

    # ======================================================

    def map_workbook(self, file_path):

        workbook = load_workbook(file_path)

        result = {}

        for sheet in workbook.worksheets:

            result[sheet.title] = self.find_keywords(sheet)

        workbook.close()

        info("Template Mapping Completed")

        return result

    # ======================================================

    def print_mapping(self, mapping):

        print()

        print("=" * 45)

        print("Detected Mapping")

        print("=" * 45)

        print()

        for sheet, fields in mapping.items():

            print(sheet)

            print("-" * 35)

            for field, position in fields.items():

                print(

                    field,

                    "->",

                    position["value"]

                )

            print()


# ==========================================================
# Global Object
# ==========================================================

mapper = ExcelMapper()


# ==========================================================
# Testing
# ==========================================================

if __name__ == "__main__":

    path = input("Excel File : ")

    mapping = mapper.map_workbook(path)

    mapper.print_mapping(mapping)