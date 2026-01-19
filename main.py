from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import pandas as pd

app = FastAPI()

df = pd.read_csv("dataset.csv")

@app.get("/pbl0203", response_class=HTMLResponse)
def tampilkan_dataset():
    table = df.head(20).to_html()
    return f"""
    <html>
        <head><title>Dataset Kaggle</title></head>
        <body>
            <h2>Dataset Kaggle</h2>
            {table}
        </body>
    </html>
    """
