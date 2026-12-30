# Excel Combiner

[![Tests](https://github.com/Mariyalaraghubhavesh1/Excel-Combiner/actions/workflows/tests.yml/badge.svg)](https://github.com/Mariyalaraghubhavesh1/Excel-Combiner/actions/workflows/tests.yml) · [Live app](https://excel-combiner-tspj.onrender.com) · [MIT License](LICENSE)

Combine multiple Excel workbooks into one consolidated workbook using Python, pandas, and Streamlit.

## Features
- Upload multiple .xlsx files
- Combine sheets by matching column names
- Add a `source_file` column for traceability
- Export a combined workbook and a summary of input files
- Validate empty or incompatible uploads

## Live demo

**[Open Excel Combiner](https://excel-combiner-tspj.onrender.com)**

The public demo runs on Render's free instance and may take a short time to wake after inactivity. Use non-sensitive sample workbooks.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Tests
```bash
python -m pytest -q
```

## Screenshots
See [screenshots/README.md](screenshots/README.md) for genuine capture guidance.

## Stack
Python · pandas · openpyxl · Streamlit · pytest

## License
Distributed under the [MIT License](LICENSE).
