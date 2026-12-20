# 🛡️ AI SMS Spam Shield

A real-time, AI-powered SMS spam and scam detection web application built with **Django** and **Machine Learning (NLP)**. Designed with a modern, responsive interface, it detects traditional spam as well as modern link-based and emotional scams.

🔗 **Live Demo:** https://sms-spam-detector-django-1.onrender.com

---

## ✨ Key Features

- **🤖 Hybrid AI & NLP Detection:** Combines a trained Machine Learning model (`.pkl`) with smart heuristic checks to catch phishing links, OTP frauds, and emotional/urgency scams.
- **🌐 Bilingual Support (English & हिंदी):** Instant one-click language toggle between English and Hindi for accessible, user-friendly threat analysis.
- **🌗 Dark & Light Mode:** Sleek, modern UI with seamless theme switching.
- **🎤 Voice Input:** Built-in speech-to-text support (`Speak`) so users can dictate suspicious messages hands-free.
- **⚡ One-Click Sample Testing:** Built-in `Test Spam SMS` and `Test Safe SMS` buttons to quickly test the detector.
- **📊 Confidence Scoring:** Displays clear prediction verdicts along with probability/confidence insights.

---

## 🛠️ Tech Stack

- **Backend:** Python, Django, Gunicorn
- **Machine Learning / NLP:** Scikit-learn, Pandas, NumPy, Pickle (`.pkl`)
- **Frontend:** HTML5, CSS3, JavaScript (Web Speech API)
- **Deployment:** Render

---

## 🚀 Run Locally

1. **Clone the repository:**
~~~bash
git clone https://github.com
cd SMS-Spam-Detector-Django
~~~

2. **Install dependencies:**
~~~bash
pip install -r requirements.txt
~~~

3. **Run the Django development server:**
~~~bash
python manage.py runserver
~~~

4. **Open in browser:**
Visit `http://127.0.0.1:8000` to test the app locally.

---

## ⚠️ Note on Live Demo
Hosted on Render's free tier—if the app hasn't been used for 15 minutes, the first request may take **30–50 seconds** to wake up the server.
