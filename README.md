# Fake News Detector

Flask backend + web frontend for your TF-IDF + Logistic Regression model.

## Setup
```bash
pip install -r requirements.txt
python train_model.py path/to/News.csv   # creates model.joblib (one time)
python app.py                            # open http://127.0.0.1:5000
```
`News.csv` needs the columns `text` and `class` (1 = real, 0 = fake), as in your notebook.

## Files
- `train_model.py` – your notebook's training code, saves the model
- `preprocess.py` – text cleaning shared by training and prediction
- `app.py` – Flask server with a `/predict` JSON endpoint
- `templates/`, `static/` – the frontend
