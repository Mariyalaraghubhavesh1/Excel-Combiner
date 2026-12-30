from io import BytesIO
from pathlib import Path
import pandas as pd

def combine_workbooks(files: list[tuple[str, bytes]]) -> tuple[bytes, int]:
    if not files:
        raise ValueError("Upload at least one Excel workbook.")
    frames = []
    for filename, payload in files:
        if not filename.lower().endswith(".xlsx"):
            raise ValueError(f"Unsupported file type: {filename}")
        try:
            frame = pd.read_excel(BytesIO(payload), engine="openpyxl")
        except Exception as exc:
            raise ValueError(f"Could not read {filename}: {exc}") from exc
        frame["source_file"] = Path(filename).name
        frames.append(frame)
    combined = pd.concat(frames, ignore_index=True, sort=False)
    output = BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        combined.to_excel(writer, index=False, sheet_name="Combined")
    return output.getvalue(), len(combined)
