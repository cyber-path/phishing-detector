from flask import Flask, render_template, request
import numpy as np
import pandas as pd
from joblib import load

from features import extract_features_from_url, vectorize_features, FEATURE_ORDER

app = Flask(__name__)
model = load("models/rf_model.pkl")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        url = request.form.get("url_input", "").strip()
        if not url:
            return render_template("index.html", error="Please enter a URL.")

        feats = extract_features_from_url(url)
        vec = np.array([vectorize_features(feats)], dtype=float)
        pred = model.predict(vec)[0]
        label = "Phishing" if pred == 1 else "Legitimate"

        return render_template("result.html", url=url, label=label, feats=feats, order=FEATURE_ORDER)

    return render_template("index.html")

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port, debug=False)
