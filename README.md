# AICURE — SIH25131
**Project:** AICURE (Student Innovation / MedTech)
**Goal:** Simple, reproducible MVP for Smart India Hackathon — symptom-based classifier + small explainability.
**Run (after creating virtual env):**
```bash
pip install -r requirements.txt
streamlit run app.py
```
**What is included**
- `app.py` — Streamlit UI to input patient info and get predicted condition and probabilities.
- `model/train_model.py` — script that generates synthetic dataset and trains a RandomForest model.
- `model/model.pkl` — trained model used by the app.
- `utils/predict.py` — helper functions to load model and produce predictions + simple explanation.
- `requirements.txt` — Python dependencies.
- `run.sh` / `run.bat` — convenience scripts.
- `README.md` — this file.

**Notes & Disclaimers**
- This is an educational MVP built for hackathon demonstration. It uses synthetic data and a simple model — not for clinical use.
- For production/real dataset, replace `model/model.pkl` with a model trained on validated clinical data and obtain necessary approvals.


## HTML Integration\nThe original uploaded HTML (aicure.html) has been added to `static/aicure.html`. The Streamlit app mirrors core concepts from that HTML including mental health assessment, analyzer placeholder, chatbot placeholder, and menses tracker.