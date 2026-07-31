"""
=========================================================
GITM Feedback Automation System

validator.py

Excel Validation Engine

Author : Nishant Khatri
=========================================================
"""

from pathlib import Path
from openpyxl import load_workbook

from logger import info, warning, error


class ExcelValidator:

    def __init__(self):

        self.errors = []

        self.warnings = []

    # ======================================================

    def clear(self):

        self.errors.clear()

        self.warnings.clear()

    # ======================================================

    def validate_file(self, file_path):

        self.clear()

        file = Path(file_path)

        if not file.exists():

            self.errors.append("File does not exist.")

            return False

        if file.suffix.lower() not in [

            ".xlsx",

            ".xlsm",

            ".xltx",

            ".xltm"

        ]:

            self.errors.append("Unsupported Excel file.")

            return False

        try:

            workbook = load_workbook(

                file_path,

                data_only=False

            )

            workbook.close()

            info(f"Validated : {file.name}")

            return True

        except Exception as e:

            self.errors.append(str(e))

            error(str(e))

            return False

    # ======================================================

    def validate_required_sheets(

            self,

            file_path,

            required_sheets):

        workbook = load_workbook(file_path)

        sheet_names = workbook.sheetnames

        workbook.close()

        for sheet in required_sheets:

            if sheet not in sheet_names:

                self.errors.append(

                    f"Missing Sheet : {sheet}"

                )

        return len(self.errors) == 0

    # ======================================================

    def validate_required_fields(

            self,

            worksheet,

            required_fields):

        found = []

        for row in worksheet.iter_rows():

            for cell in row:

                if cell.value is None:

                    continue

                value = str(cell.value).strip().lower()

                for field in required_fields:

                    if value == field.lower():

                        found.append(field)

        for field in required_fields:

            if field not in found:

                self.errors.append(

                    f"Missing Field : {field}"

                )

        return len(self.errors) == 0

    # ======================================================

    def validate_duplicate_roll_numbers(

            self,

            worksheet,

            roll_column,

            start_row):

        rolls = set()

        duplicates = []

        for row in range(

                start_row,

                worksheet.max_row + 1):

            value = worksheet[
                f"{roll_column}{row}"
            ].value

            if value is None:

                continue

            if value in rolls:

                duplicates.append(value)

            else:

                rolls.add(value)

        if duplicates:

            self.errors.append(

                f"Duplicate Roll Numbers : {duplicates}"

            )

            return False

        return True

    # ======================================================

    def validate_empty_names(

            self,

            worksheet,

            name_column,

            start_row):

        empty_rows = []

        for row in range(

                start_row,

                worksheet.max_row + 1):

            value = worksheet[
                f"{name_column}{row}"
            ].value

            if value in [

                None,

                ""

            ]:

                empty_rows.append(row)

        if empty_rows:

            self.warnings.append(

                f"Empty Student Names : {empty_rows}"

            )

        return True

    # ======================================================

    def validate_feedback(

            self,

            worksheet,

            columns,

            start_row):

        valid = [

            1,

            2,

            3,

            4,

            5

        ]

        for column in columns:

            for row in range(

                    start_row,

                    worksheet.max_row + 1):

                value = worksheet[
                    f"{column}{row}"
                ].value

                if value is None:

                    continue

                if value not in valid:

                    self.errors.append(

                        f"Invalid Rating : {column}{row}"

                    )

        return len(self.errors) == 0

    # ======================================================

    def validate_semester(self, semester):

        valid = [

            "1","2","3","4",

            "5","6","7","8"

        ]

        if str(semester) not in valid:

            self.errors.append(

                f"Invalid Semester : {semester}"

            )

            return False

        return True

    # ======================================================

    def validate_section(self, section):

        valid = [

            "A","B","C","D","E"

        ]

        if section.upper() not in valid:

            self.errors.append(

                f"Invalid Section : {section}"

            )

            return False

        return True

    # ======================================================

    def validate_session(self, session):

        if "-" not in session:

            self.errors.append(

                "Invalid Session Format"

            )

            return False

        return True

    # ======================================================

    def has_errors(self):

        return len(self.errors) > 0

    # ======================================================

    def has_warnings(self):

        return len(self.warnings) > 0

    # ======================================================

    def report(self):

        print()

        print("=" * 50)

        print("VALIDATION REPORT")

        print("=" * 50)

        print()

        if self.errors:

            print("ERRORS")

            print("-" * 30)

            for err in self.errors:

                print(err)

            print()

        if self.warnings:

            print("WARNINGS")

            print("-" * 30)

            for warn in self.warnings:

                print(warn)

            print()

        if not self.errors and not self.warnings:

            print("No Validation Issues Found")

        print("=" * 50)


validator = ExcelValidator()


if __name__ == "__main__":

    path = input("Excel File : ")

    if validator.validate_file(path):

        print("Excel File Valid")

    else:

        print("Excel File Invalid")

    validator.report()