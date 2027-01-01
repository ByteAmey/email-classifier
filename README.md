<div align="center">

# 📧 Email Spam Classifier

**Paste an email and find out whether it's spam or ham.**

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-backend-009688?logo=fastapi&logoColor=white)
![Test accuracy](https://img.shields.io/badge/test%20accuracy-98.09%25-brightgreen)

</div>

---

> [!IMPORTANT]
> The **dataset** and the **trained model** are not in this repository because they are too large.
> Add the dataset yourself, then train the model once. See [Getting started](#-getting-started).

## ✨ Features

- 🔍 Classifies email text as **Spam** or **Ham** (not spam)
- 📊 Shows how confident the model is
- 🌐 Simple dark-themed web page
- ⚡ REST API built with FastAPI
- 📓 Jupyter notebook that walks through the model step by step

## 🧠 How it works

```mermaid
flowchart LR
    A[Email text] --> B[TF-IDF vectorizer] --> C[Logistic Regression] --> D[Spam or Ham + confidence]
```

English stop words are removed and the text is turned into TF-IDF features, which Logistic Regression then classifies.

## 📈 Results

The model was trained on 155,081 emails and tested on 38,771 emails it had not seen.

| Metric | Score |
|---|---|
| Training accuracy | 98.56% |
| Test accuracy | **98.09%** |

| Class | Precision | Recall | F1-score | Test emails |
|---|---|---|---|---|
| Spam | 97.39% | 98.62% | 98.00% | 18,451 |
| Ham | 98.74% | 97.60% | 98.16% | 20,320 |

| | Predicted Spam | Predicted Ham |
|---|---|---|
| **Actual Spam** | 18,197 | 254 |
| **Actual Ham** | 488 | 19,832 |

## 📁 Project structure

```text
email-classifier/
├── backend/
│   └── server.py              # FastAPI app
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
├── model/
│   ├── explore.py             # Loads and explores the data
│   ├── train.py               # Trains and saves the model
│   └── model.ipynb            # Notebook version
├── data/                      # ⚠️ Not included
│   └── spam_Emails_data.csv
├── saved_models/              # ⚠️ Not included (created by training)
│   └── trained_model.joblib
├── requirements.txt
└── README.md
```

## 🚀 Getting started

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/email-classifier.git
cd email-classifier
```

### 2. Install the dependencies

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt uvicorn
```

### 3. Add the dataset

Create a `data` folder in the project root and put your CSV file in it:

```text
data/spam_Emails_data.csv
```

The file needs these two columns:

| Column | Content |
|---|---|
| `label` | `Spam` or `Ham` |
| `text` | The email text |

The results above come from a dataset of 193,852 emails (102,160 ham and 91,692 spam). A different dataset will give different scores.

### 4. Train the model

```bash
python model/train.py
```

This prints the evaluation report and creates `saved_models/trained_model.joblib`.

### 5. Start the app

```bash
python backend/server.py
```

Open **http://127.0.0.1:8000** in your browser, paste an email and click **Check email**.

## 🔌 API

`POST /predict`

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "Congratulations! You have won a free prize. Click here to claim."}'
```

The response has this shape (the confidence value is only an example):

```json
{ "label": "Spam", "confidence": 97.5 }
```

Interactive API docs are available at `http://127.0.0.1:8000/docs`.

## ⚠️ Limitations

- The model is meant for English emails.
- It only reads the text. It does not check senders, links or attachments.
- Accuracy on your own inbox may be lower than the test score, especially for emails unlike those in the training data.
- This is a learning project, not a replacement for a real spam filter.
