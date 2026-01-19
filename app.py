from flask import Flask, render_template_string
import pandas as pd

app = Flask(__name__)

df = pd.read_csv("dataset.csv")

@app.route("/pbl0203")
def pbl0203():
    return render_template_string("""
    <h2>Dataset Kaggle</h2>
    {{ table | safe }}
    """, table=df.head(20).to_html())

if __name__ == "__main__":
    app.run(debug=True)
