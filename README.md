# Excel Combiner

Combine multiple Excel workbooks into one consolidated workbook using Python, pandas and Streamlit.

## Features
- Upload multiple .xlsx files
- Combine sheets by matching column names
- Add a source_file column for traceability
- Export a combined workbook and a summary of input files
- Clear validation for empty or incompatible uploads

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
pytest -q
```

## Screenshots
Add genuine screenshots captured from the running app to `screenshots/`.

## Deployment
A Render Blueprint is included. Review the configuration and approve deployment in your Render account before publishing.

## Stack
Python · pandas · openpyxl · Streamlit · pytest

## License
MIT
