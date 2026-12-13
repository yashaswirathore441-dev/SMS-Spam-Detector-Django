## 🌐 Live Demo ##
**Try the live application here:** [Live Web App](Yashaswirathore876.pythonanywhere.com)
# 📩 SMS Spam Detector (NLP + Django Web App)

An end-to-end Machine Learning and Natural Language Processing (NLP) web application built with **Python** and **Django**. This project classifies text messages as **Spam** or **Normal (Safe)** in real time along with a prediction confidence percentage.

---

## 🚀 Key Features
* **Real-Time Classification:** Instantly predicts whether an SMS or text message is Spam or Safe.
* **Confidence Score:** Displays how confident the model is about its prediction (e.g., `94.5% Sure`).
* **Pre-trained ML Pipeline:** Uses `joblib` to load a serialized `CountVectorizer` and `Multinomial Naive Bayes` model for fast inference without retraining on every request.
* **Clean Web Interface:** Simple and responsive HTML/CSS frontend connected to a Django backend.

---

## 🛠️ Tech Stack
* **Backend Framework:** Django (Python)
* **Machine Learning & NLP:** Scikit-learn (`CountVectorizer`, `MultinomialNB`)
* **Model Serialization:** Joblib
* **Frontend:** HTML5, CSS3
* **Database:** SQLite3

---

## 📂 Project Structure
```text
SMS-Spam-Detector-Django/
├── mywebsite/          # Main Django project configuration (settings, urls)
├── nlp_app/            # Core application containing views, URLs, and ML assets
│   ├── templates/      # HTML frontend (index.html)
│   ├── train_model.py  # Script to train and save the NLP model
│   ├── model.pkl       # Saved Multinomial Naive Bayes model
│   └── vectorizer.pkl  # Saved CountVectorizer
├── manage.py           # Django CLI utility
└── requirements.txt    # Python dependencies
```

---

## ⚙️ How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd SMS-Spam-Detector-Django
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   ```

3. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations and start the server:**
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

5. **Open in browser:**
   Visit `http://127.0.0` to test the application.
