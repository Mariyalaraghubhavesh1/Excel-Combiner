import streamlit as st
from combiner import combine_workbooks

st.set_page_config(page_title="Excel Combiner", page_icon="📊")
st.title("📊 Excel Combiner")
st.write("Combine .xlsx files into one workbook and retain the source filename for every row.")
files = st.file_uploader("Upload Excel workbooks", type=["xlsx"], accept_multiple_files=True)
if st.button("Combine workbooks", type="primary", disabled=not files):
    try:
        payload, rows = combine_workbooks([(f.name, f.getvalue()) for f in files])
        st.success(f"Combined {len(files)} workbook(s) into {rows} row(s).")
        st.download_button("Download combined workbook", payload, "combined_workbook.xlsx",
                           "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    except ValueError as exc:
        st.error(str(exc))
