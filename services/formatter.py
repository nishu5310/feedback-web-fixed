"""
==========================================================
GITM Feedback Automation System

formatter.py

Excel Formatting Engine

Author : Nishant Khatri
==========================================================
"""

from copy import copy

from openpyxl.styles import PatternFill
from openpyxl.styles import Border
from openpyxl.styles import Side
from openpyxl.styles import Font
from openpyxl.styles import Alignment
from openpyxl.styles import Protection


class ExcelFormatter:

    def __init__(self):

        pass

    # =====================================================

    def copy_font(self, source, target):

        target.font = copy(source.font)

    # =====================================================

    def copy_fill(self, source, target):

        target.fill = copy(source.fill)

    # =====================================================

    def copy_border(self, source, target):

        target.border = copy(source.border)

    # =====================================================

    def copy_alignment(self, source, target):

        target.alignment = copy(source.alignment)

    # =====================================================

    def copy_number_format(self, source, target):

        target.number_format = source.number_format

    # =====================================================

    def copy_protection(self, source, target):

        target.protection = copy(source.protection)

    # =====================================================

    def copy_style(self, source, target):

        self.copy_font(source, target)

        self.copy_fill(source, target)

        self.copy_border(source, target)

        self.copy_alignment(source, target)

        self.copy_number_format(source, target)

        self.copy_protection(source, target)

    # =====================================================

    def copy_row_height(self, worksheet, source_row, target_row):

        if source_row in worksheet.row_dimensions:

            worksheet.row_dimensions[target_row].height = \
                worksheet.row_dimensions[source_row].height

    # =====================================================

    def copy_column_width(self, worksheet, source_column, target_column):

        if source_column in worksheet.column_dimensions:

            worksheet.column_dimensions[target_column].width = \
                worksheet.column_dimensions[source_column].width

    # =====================================================

    def copy_merged_cells(self, worksheet):

        merged = list(worksheet.merged_cells.ranges)

        worksheet.merged_cells.ranges.clear()

        for rng in merged:

            worksheet.merge_cells(str(rng))

    # =====================================================

    def copy_page_setup(self, source_sheet, target_sheet):

        target_sheet.page_setup = copy(source_sheet.page_setup)

        target_sheet.page_margins = copy(source_sheet.page_margins)

        target_sheet.sheet_properties = copy(source_sheet.sheet_properties)

        target_sheet.print_options = copy(source_sheet.print_options)

    # =====================================================

    def copy_header_footer(self, source_sheet, target_sheet):

        target_sheet.oddHeader = copy(source_sheet.oddHeader)

        target_sheet.oddFooter = copy(source_sheet.oddFooter)

        target_sheet.evenHeader = copy(source_sheet.evenHeader)

        target_sheet.evenFooter = copy(source_sheet.evenFooter)

    # =====================================================

    def copy_freeze_panes(self, source_sheet, target_sheet):

        target_sheet.freeze_panes = source_sheet.freeze_panes

    # =====================================================

    def copy_print_area(self, source_sheet, target_sheet):

        target_sheet.print_area = source_sheet.print_area

    # =====================================================

    def apply_title_style(self, cell):

        cell.font = Font(

            bold=True,

            size=14

        )

        cell.alignment = Alignment(

            horizontal="center",

            vertical="center"

        )

    # =====================================================

    def apply_header_style(self, cell):

        cell.font = Font(

            bold=True

        )

        cell.fill = PatternFill(

            fill_type="solid",

            fgColor="D9EAD3"

        )

        thin = Side(style="thin")

        cell.border = Border(

            left=thin,

            right=thin,

            top=thin,

            bottom=thin

        )

        cell.alignment = Alignment(

            horizontal="center",

            vertical="center"

        )

    # =====================================================

    def apply_data_style(self, cell):

        thin = Side(style="thin")

        cell.border = Border(

            left=thin,

            right=thin,

            top=thin,

            bottom=thin

        )

        cell.alignment = Alignment(

            horizontal="left",

            vertical="center"

        )

    # =====================================================

    def apply_feedback_style(self, cell):

        cell.font = Font(

            bold=True

        )

        cell.alignment = Alignment(

            horizontal="center"

        )

    # =====================================================

    def duplicate_row_style(

            self,

            worksheet,

            source_row,

            target_row):

        for column in range(

                1,

                worksheet.max_column + 1):

            source = worksheet.cell(

                source_row,

                column

            )

            target = worksheet.cell(

                target_row,

                column

            )

            self.copy_style(

                source,

                target

            )

        self.copy_row_height(

            worksheet,

            source_row,

            target_row

        )

    # =====================================================

    def duplicate_column_style(

            self,

            worksheet,

            source_column,

            target_column):

        for row in range(

                1,

                worksheet.max_row + 1):

            source = worksheet.cell(

                row,

                source_column

            )

            target = worksheet.cell(

                row,

                target_column

            )

            self.copy_style(

                source,

                target

            )

formatter = ExcelFormatter()


if __name__ == "__main__":

    print("Formatter Module Ready")