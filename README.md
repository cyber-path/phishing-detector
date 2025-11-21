# Phishing URL Detector

AI-powered phishing detection using Machine Learning with a modern, professional web interface.

## Features

- **Machine Learning Model**: Random Forest classifier trained on URL features
- **Real-time Detection**: Instant analysis of any URL
- **Modern UI**: Professional design inspired by Apple and Meta
- **Cybersecurity Theme**: Animated background with threat visualization
- **14 Feature Analysis**: Comprehensive URL pattern analysis

## Tech Stack

- **Backend**: Flask (Python)
- **ML**: scikit-learn, pandas, numpy
- **Feature Extraction**: tldextract, beautifulsoup4
- **Frontend**: Bootstrap 5, Custom CSS with animations
- **Deployment**: Gunicorn (production-ready)

## Local Setup

1. Clone the repository
2. Create virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate virtual environment:
   - Windows: `.venv\Scripts\activate`
   - Linux/Mac: `source .venv/bin/activate`
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the app:
   ```bash
   python app.py
   ```
6. Open browser: `http://localhost:5000`

## Deploy to Render

### Prerequisites
- GitHub account
- Render account (free tier available)

### Deployment Steps

1. **Push to GitHub**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

2. **Deploy on Render**:
   - Go to https://render.com
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Render auto-detects `render.yaml`
   - Click "Create Web Service"
   - Wait 5-10 minutes for deployment

3. **Your app will be live** at: `https://your-app-name.onrender.com`

## Features Analyzed

1. URL Length
2. Domain Length
3. Path Length
4. Query Length
5. Special Characters Count
6. HTTPS Usage
7. Subdomain Count
8. Suspicious Keywords
9. URL Entropy
10. @ Symbol Presence
11. Double Slash in Path
12. IP Address Detection
13. Shortened Domain Detection
14. Digit Count

## Team

Made with ❤️ by:
- **Poornima Singh**
- **Niharika Singh**
- **Riddhi Chahar**

## License

MIT License - Feel free to use this project for learning and development!
