# services/excel_export.py


from pathlib import Path

import pandas as pd
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side


def _format_sheet(worksheet):
    """Apply common formatting to an Excel sheet."""

    header_fill = PatternFill(
        fill_type="solid",
        fgColor="1F4E78",
    )

    header_font = Font(
        bold=True,
        color="FFFFFF",
        size=11,
    )

    thin_border = Border(
        bottom=Side(
            style="thin",
            color="D9E2F3",
        )
    )

    # Format header
    for cell in worksheet[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(
            horizontal="center",
            vertical="center",
        )

    worksheet.row_dimensions[1].height = 25

    # Format data cells
    for row in worksheet.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(
                horizontal="center",
                vertical="center",
            )
            cell.border = thin_border

    # Automatically adjust column widths
    for column_cells in worksheet.columns:
        column_letter = column_cells[0].column_letter

        max_length = max(len(str(cell.value or "")) for cell in column_cells)

        worksheet.column_dimensions[column_letter].width = min(
            max(max_length + 3, 12),
            35,
        )

    worksheet.freeze_panes = "A2"
    worksheet.auto_filter.ref = worksheet.dimensions


def _format_numeric_columns(worksheet):
    """Format floating-point values."""

    for column_cells in worksheet.iter_cols(min_row=2):
        header = worksheet.cell(
            row=1,
            column=column_cells[0].column,
        ).value

        if header is None:
            continue

        if (
            "makespan" in str(header).lower()
            or "runtime" in str(header).lower()
            or "improvement" in str(header).lower()
        ):
            for cell in column_cells:
                if isinstance(cell.value, (int, float)):
                    cell.number_format = "0.000000"


def export_excel_report(
    results: pd.DataFrame,
    summary: pd.DataFrame,
    ranking: pd.DataFrame,
    improvement: pd.DataFrame,
    output_path: str = "results/cloudbench_results.xlsx",
) -> str:
    """
    Export experiment results and statistical metrics
    into a formatted Excel workbook.
    """

    output_file = Path(output_path)

    output_file.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    sheets = {
        "Raw Results": results,
        "Statistical Summary": summary,
        "Algorithm Ranking": ranking,
        "Improvement": improvement,
        "Scenario 1": summary[summary["scenario"] == "Scenario 1"],
        "Scenario 2": summary[summary["scenario"] == "Scenario 2"],
    }

    with pd.ExcelWriter(
        output_file,
        engine="openpyxl",
    ) as writer:

        for sheet_name, dataframe in sheets.items():
            dataframe.to_excel(
                writer,
                sheet_name=sheet_name,
                index=False,
            )

        workbook = writer.book

        for worksheet in workbook.worksheets:
            _format_sheet(worksheet)
            _format_numeric_columns(worksheet)

        # Highlight improvement values
        improvement_sheet = workbook["Improvement"]

        improvement_column = None

        for cell in improvement_sheet[1]:
            if cell.value == "improvement_percent":
                improvement_column = cell.column
                break

        if improvement_column is not None:
            column_letter = improvement_sheet.cell(
                row=1, column=improvement_column
            ).column_letter

            improvement_sheet.conditional_formatting.add(
                f"{column_letter}2:{column_letter}{improvement_sheet.max_row}",
                ColorScaleRule(
                    start_type="min",
                    start_color="F8696B",
                    mid_type="percentile",
                    mid_value=50,
                    mid_color="FFEB84",
                    end_type="max",
                    end_color="63BE7B",
                ),
            )

    return str(output_file.resolve())
