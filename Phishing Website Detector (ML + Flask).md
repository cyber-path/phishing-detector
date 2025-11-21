# Phishing Website Detector (ML + Flask)

## Overview
This project trains a machine learning model to classify URLs as phishing or legitimate using handcrafted features.
A Flask web app lets users input a URL and see the prediction.

## Features
- URL-based feature extraction (length, special chars, HTTPS, subdomains, suspicious keywords, etc.)
- Random Forest classifier (or Decision Tree)
- Accuracy report on test set
- Simple Bootstrap UI

## Setup
1. Create a virtual environment and install dependencies:
   - python -m venv venv
   - source venv/bin/activate  (Windows: venv\\Scripts\\activate)
   - pip install -r requirements.txt

2. Place your dataset at: data/phishing_dataset.csv
   - CSV must include a 'url' column and a 'label' column.
   - 'label' values: 1 for phishing, 0 for legitimate.

3. Train the model:
   - python model_training.py
   - This creates models/rf_model.pkl

4. Run the web app:
   - python app.py
   - Open http://127.0.0.1:5000 in your browser.

## Dataset
You can use any phishing URL dataset that has URL strings and binary labels.
Common format:
url,label
http://example.com/login,0
http://malicious.ru/paypal-update,1

## Notes
- The web app extracts features directly from the provided URL string (no third-party lookups).
- For stronger performance, expand features (WHOIS domain age, SSL certificate checks, redirections), or try Gradient Boosting/XGBoost.
