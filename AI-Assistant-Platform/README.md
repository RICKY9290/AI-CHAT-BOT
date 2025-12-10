📘 AI-Assistant-Platform

A multi-module AI chatbot platform containing:

web-demo/ — Static HTML/CSS/JS chatbot UI (no backend)

streamlit-chatbot/ — Python + Streamlit chatbot using intents.json

admin-dashboard/ — Minimal React-based admin panel (demo)

This repository demonstrates a complete chatbot system with frontend, backend, and admin tools.

🚀 Run the Static Web Demo

The static demo requires no backend and runs directly in the browser.

▶ Option 1 — Double-click

Open:

web-demo/index.html

▶ Option 2 — Using Live Server (VS Code)

Install Live Server extension

Right-click index.html

Select “Open with Live Server”

🤖 Run the Streamlit Chatbot (Python)

This is the main working chatbot that uses intents.json to generate responses.

1️⃣ Create & activate virtual environment
Windows:
python -m venv venv
venv\Scripts\activate

Mac/Linux:
python3 -m venv venv
source venv/bin/activate

2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Run Streamlit app
cd streamlit-chatbot
streamlit run app.py

4️⃣ Open in browser

Streamlit shows a link like:

http://localhost:8501


Open it to start the chatbot.

🛠️ Run the React Admin Dashboard (Dev Mode)

Used to preview admin UI (no backend saving yet).

cd admin-dashboard
npm install
npm start


Then open:

http://localhost:3000

📝 Notes & Future Improvements
🔹 Connect Admin Dashboard to Backend

To allow saving/editing intents.json, implement an API:

Build a small Flask / FastAPI backend endpoint

Call it from React using fetch() or Axios

🔹 Upgrade to ML Chatbot

You can convert the current rule-based chatbot into an ML/NLP model by training on intents.json:

Bag-of-Words + Neural Network (TensorFlow/PyTorch)

spaCy / NLTK tokenizer

Sentence similarity model

This allows:

Intent classification

Context tracking

Better accuracy

📂 Project Structure Overview
AI-Assistant-Platform/
│
├── web-demo/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── streamlit-chatbot/
│   ├── app.py
│   ├── intents.json
│   └── model.py (optional)
│
├── admin-dashboard/
│   ├── src/
│   └── package.json
│
└── requirements.txt