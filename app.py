import os
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Supervising Drug Analysis API")

# Enable CORS so your frontend can communicate with the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load your dataset safely
CSV_FILE = "sahana dataset.csv"

if not os.path.exists(CSV_FILE):
    raise FileNotFoundError(f"Could not find '{CSV_FILE}' in the current directory.")

df = pd.read_csv(CSV_FILE)
df.columns = df.columns.str.strip()  # Clean whitespace from column names

# Automatically detect the column for drug names
# Looks for 'Drug_Name', 'drug_name', or defaults to the first column
drug_column = None
for col in df.columns:
    if "drug" in col.lower():
        drug_column = col
        break
if not drug_column:
    drug_column = df.columns[0]

@app.get("/api/analyze")
def analyze_drug(name: str):
    if not name:
        raise HTTPException(status_code=400, detail="Please provide a drug name to search.")
    
    # Perform a case-insensitive partial match search
    results = df[df[drug_column].str.contains(name, case=False, na=False)]
    
    if results.empty:
        raise HTTPException(status_code=404, detail=f"No analysis records found for '{name}'.")
    
    # Return matched records as clean JSON data
    return results.to_dict(orient="records")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
