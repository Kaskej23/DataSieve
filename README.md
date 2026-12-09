# CSV & Excel Row Extractor

A desktop GUI that **keeps rows matching one or more keywords** and exports those rows to a new file. The original file is never changed.

## Supported input
- CSV (`.csv`)
- Excel (`.xlsx`, `.xls`)
- LibreOffice Calc (`.ods`)

CSV files export as CSV. Excel and ODS inputs export as `.xlsx`. For workbooks, each sheet is searched and the matching rows are written to the corresponding output sheet.

## Search behavior
- Enter one keyword or phrase per line, or separate terms with commas.
- **OR:** keep a row if at least one keyword occurs in any searched cell.
- **AND:** keep a row only if every keyword occurs somewhere in that row. The keywords may occur in different columns.
- Matching is case-insensitive by default; enable the case-sensitive option if needed.
- Search all columns or specify column names separated by commas.
- Preview matching and non-matching row counts before exporting.
- Output filenames default to `_matched`; the source file is not overwritten.

## Run on macOS from source

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python csv_excel_cleaner.py
```

If Tkinter is missing from a Homebrew Python 3.12 installation, install its matching package with `brew install python-tk@3.12`.

## Build a standalone macOS app

Build on the Mac using the same Python environment that has working Tkinter:

```bash
python -m pip install pyinstaller
pyinstaller --noconfirm --clean --windowed --name "CSV Excel Row Extractor" csv_excel_cleaner.py
```

The app bundle is created at `dist/CSV Excel Row Extractor.app`. Copy it to Applications or another location. The first launch may require using Finder's Open command if macOS displays a security confirmation.

## Windows and Linux builds

PyInstaller packages for the operating system on which it is run; it does not create native Windows and Linux builds from macOS. Run the same build command on a Windows machine for the `.exe`, and on a Linux machine for its executable. Install the dependencies in `requirements.txt` and PyInstaller first. Each operating system requires its own build.

## Limitations

The output preserves cell values and sheet names, but it rewrites the workbook; advanced formatting, macros, formulas, charts, and pivot tables are not preserved. `.xls` and `.ods` inputs are exported as `.xlsx`.
