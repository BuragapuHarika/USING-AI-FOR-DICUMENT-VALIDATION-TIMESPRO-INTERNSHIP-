import os
import pandas as pd

def validate_resumes(base_path):
    results = []
    for filename in os.listdir(base_path):
        if filename.endswith(".pdf"):
            results.append({
                "File Name": filename,
                "Validation Status": "OK" if "resume" in filename.lower() else "Check"
            })
    return pd.DataFrame(results)
