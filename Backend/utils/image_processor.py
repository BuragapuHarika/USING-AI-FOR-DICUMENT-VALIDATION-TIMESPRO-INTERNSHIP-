import os
import pandas as pd

def validate_images(train_path, test_path):
    results = []

    for file in os.listdir(train_path):
        if file.lower().endswith(('.jpg', '.jpeg', '.png')):
            results.append({
                "File Name": file,
                "Dataset": "Training",
                "Validation Status": "OK"
            })

    for file in os.listdir(test_path):
        if file.lower().endswith(('.jpg', '.jpeg', '.png')):
            results.append({
                "File Name": file,
                "Dataset": "Testing",
                "Validation Status": "OK"
            })

    return pd.DataFrame(results)
