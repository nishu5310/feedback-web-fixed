"""
==========================================================
GITM Feedback Automation System

writer.py

Excel Data Writer

Author : Nishant Khatri
==========================================================
"""

import os
import shutil

from copy import copy
from pathlib import Path

from openpyxl import load_workbook
from openpyxl.cell.cell import MergedCell

from logger import info, error
from config import OUTPUT_DIR


class ExcelWriter:

    def __init__(self):

        self.workbook = None

        self.file = None

    # =====================================================

    def open(self, file_path):

        self.file = file_path

        self.workbook = load_workbook(
            file_path,
            keep_vba=Path(file_path).suffix.lower() == ".xlsm"
        )

        info(f"Workbook Opened : {file_path}")

    # =====================================================

    def save(self, output_name=None):

        if output_name is None:

            output_name = Path(self.file).name

        output_path = OUTPUT_DIR / output_name

        self.workbook.save(output_path)

        info(f"Workbook Saved : {output_path}")

        return output_path

    def save_as(self, destination):
        """Save the open workbook to an explicit output location."""
        destination = Path(destination)
        destination.parent.mkdir(parents=True, exist_ok=True)
        self.workbook.save(destination)
        info(f"Workbook Saved : {destination}")
        return destination

    # =====================================================

    def close(self):

        if self.workbook:

            self.workbook.close()

            self.workbook = None

    # =====================================================

    def write(self,
              sheet_name,
              cell_address,
              value):

        sheet = self.workbook[sheet_name]

        cell = sheet[cell_address]

        if isinstance(cell, MergedCell):

            return False

        cell.value = value

        return True

    # =====================================================

    def write_mapping(self,
                      mapping,
                      data):

        """
        mapping

        {

            "Sheet1":{

                "faculty":{

                    "value":"C5"

                }

            }

        }

        """

        for sheet_name in mapping:

            if sheet_name not in self.workbook.sheetnames:

                continue

            sheet_map = mapping[sheet_name]

            for field in sheet_map:

                if field not in data:

                    continue

                cell = sheet_map[field]["value"]

                self.write(

                    sheet_name,

                    cell,

                    data[field]

                )

        info("Mapping Applied Successfully")

    # =====================================================

    def write_student_table(
            self,
            sheet_name,
            start_row,
            roll_col,
            name_col,
            students):

        sheet = self.workbook[sheet_name]

        row = start_row

        for student in students:

            sheet[f"{roll_col}{row}"] = student["roll"]

            sheet[f"{name_col}{row}"] = student["name"]

            row += 1

        info(f"{len(students)} Students Written")

    # =====================================================

    def copy_template(self,
                      template,
                      destination):

        shutil.copy(template, destination)

        info("Template Copied")

    # =====================================================

    def duplicate_style(
            self,
            source_cell,
            target_cell):

        target_cell.font = copy(source_cell.font)

        target_cell.fill = copy(source_cell.fill)

        target_cell.border = copy(source_cell.border)

        target_cell.alignment = copy(source_cell.alignment)

        target_cell.number_format = copy(source_cell.number_format)

        target_cell.protection = copy(source_cell.protection)

    # =====================================================

    def preserve_formula(
            self,
            sheet_name,
            cell):

        sheet = self.workbook[sheet_name]

        return sheet[cell].data_type == "f"

    # =====================================================

    def batch_generate(
            self,
            file_list,
            mapping,
            data):

        outputs = []

        for file in file_list:

            try:

                self.open(file)

                self.write_mapping(mapping, data)

                output = self.save(

                    Path(file).name

                )

                outputs.append(output)

                self.close()

            except Exception as e:

                error(str(e))

        info(f"{len(outputs)} Files Generated")

        return outputs

    # =====================================================

    def workbook_info(self):

        return {

            "file": self.file,

            "sheets": self.workbook.sheetnames,

            "count": len(self.workbook.sheetnames)

        }


writer = ExcelWriter()


if __name__ == "__main__":

    print("Excel Writer Ready")
