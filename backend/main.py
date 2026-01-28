from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import uuid
import numpy as np
from collections import Counter

app = FastAPI(
    title="CSV Processing API",
    description="Upload CSV files and explore dataset statistics",
    version="1.0"
)

# -------------------------
# CORS Configuration
# -------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True
)

# -------------------------
# Temporary Dataset Store
# -------------------------
data_store: dict[str, pd.DataFrame] = {}

# -------------------------
# Basic APIs
# -------------------------
@app.get("/")
def home():
    return {"message": "Service is up and running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

# -------------------------
# CSV Upload Endpoint
# -------------------------
@app.post("/api/upload")
async def upload_file(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="CSV format required")

    try:
        dataframe = pd.read_csv(file.file)
    except Exception:
        raise HTTPException(status_code=400, detail="Failed to read CSV")

    uid = str(uuid.uuid4())
    data_store[uid] = dataframe

    column_types = {c: str(dataframe[c].dtype) for c in dataframe.columns}

    return {
        "dataset_id": uid,
        "columns": column_types
    }

# -------------------------
# Fetch Table Data
# -------------------------
@app.get("/api/dataset/{dataset_id}/table")
def fetch_table(dataset_id: str):
    if dataset_id not in data_store:
        raise HTTPException(status_code=404, detail="Dataset does not exist")

    df = data_store[dataset_id]

    return {
        "dataset_id": dataset_id,
        "columns": df.columns.tolist(),
        "rows": df.to_dict(orient="records")
    }

# -------------------------
# Column Statistics
# -------------------------
@app.get("/api/dataset/{dataset_id}/column/{column}/stats")
def column_statistics(dataset_id: str, column: str):
    if dataset_id not in data_store:
        raise HTTPException(status_code=404, detail="Dataset not found")

    df = data_store[dataset_id]

    if column not in df.columns:
        raise HTTPException(status_code=404, detail="Column not found")

    series = df[column]
    missing_count = int(series.isna().sum())

    if pd.api.types.is_numeric_dtype(series):
        cleaned = series.dropna()

        if cleaned.empty:
            return {
                "column": column,
                "type": "numeric",
                "min": None,
                "max": None,
                "mean": None,
                "median": None,
                "mode": None,
                "missing": missing_count
            }

        freq = Counter(cleaned.tolist())
        most_common = freq.most_common(1)[0][0]

        return {
            "column": column,
            "type": "numeric",
            "min": float(cleaned.min()),
            "max": float(cleaned.max()),
            "mean": float(cleaned.mean()),
            "median": float(cleaned.median()),
            "mode": most_common,
            "missing": missing_count
        }

    # Non-numeric columns
    text_data = series.dropna().astype(str)
    common_value = text_data.mode().iloc[0] if not text_data.empty else None

    return {
        "column": column,
        "type": "non-numeric",
        "min": "N/A",
        "max": "N/A",
        "mean": "N/A",
        "median": "N/A",
        "mode": common_value,
        "missing": missing_count
    }

# -------------------------
# Histogram Endpoint
# -------------------------
@app.get("/api/dataset/{dataset_id}/column/{column}/hist")
def histogram(dataset_id: str, column: str):
    if dataset_id not in data_store:
        raise HTTPException(status_code=404, detail="Dataset not found")

    df = data_store[dataset_id]

    if column not in df.columns:
        raise HTTPException(status_code=404, detail="Column not found")

    series = df[column]

    if not pd.api.types.is_numeric_dtype(series):
        return {
            "column": column,
            "type": "non-numeric",
            "message": "Histogram available only for numeric columns"
        }

    values = series.dropna()

    if values.empty:
        return {
            "column": column,
            "type": "numeric",
            "bins": [],
            "counts": []
        }

    counts, bins = np.histogram(values, bins=30)

    return {
        "column": column,
        "type": "numeric",
        "bins": bins.tolist(),
        "counts": counts.tolist()
    }