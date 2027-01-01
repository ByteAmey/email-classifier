<div align="center">

# 📧 Email Spam Classifier

### Spam or ham? Paste an email and find out.

![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Accuracy](https://img.shields.io/badge/accuracy-98.09%25-brightgreen?style=for-the-badge)

[Features](#-features) • [How it works](#-how-it-works) • [Results](#-results) • [Getting started](#-getting-started) • [API](#-api)

| 🎯 Test accuracy | 📚 Emails in dataset | 🧪 Emails tested |
|:---:|:---:|:---:|
| **98.09%** | **193,852** | **38,771** |

</div>

---

## ✨ Features

| | |
|---|---|
| 🔍 **Instant check** | Labels email text as **Spam** or **Ham** (not spam) |
| 📊 **Confidence score** | Shows how sure the model is |
| 🌙 **Clean web page** | Simple dark-themed interface |
| ⚡ **REST API** | Built with FastAPI |
| 📓 **Notebook** | Walks through the model step by step |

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

<details>
<summary><b>Click to view the folder layout</b></summary>
<br>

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
├── data/                      # Add your dataset here
│   └── spam_Emails_data.csv
├── saved_models/              # Created by training
│   └── trained_model.joblib
├── requirements.txt
└── README.md
```

</details>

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

---

<div align="center">

⭐ **If you like this project, give it a star!** ⭐

</div>
