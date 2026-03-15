# 📈 KGroww – Intelligent Financial Portfolio & News Assistant (Version 1)

KGroww is an AI-powered financial assistant that helps users analyze market sentiment, predict stock trends, and interact with financial documents using an AI chatbot.

This project integrates multiple AI and data services into a single dashboard.

---

# 🚀 Features

### 🔐 User Authentication
- User Registration
- Login & Logout
- Password hashing
- Session-based authentication
- MySQL database storage

### 📊 Stock Prediction
- underway

### 📰 Financial News Sentiment
- Fetches latest financial news
- AI sentiment analysis (Positive / Negative / Neutral)
- Market sentiment summary

### 🤖 AI Document Chatbot
- Upload financial reports (PDF / DOCX / CSV)
- Ask questions about the document
- AI-generated summarized responses

### 📈 Interactive Dashboard
- Clean financial dashboard UI
- Market news feed
- Stock prediction panel
- Integrated chatbot

---

# 🏗️ Project Architecture
```
KGroww
│
├── app.py
├── config.py
├── requirements.txt
│
├── modules
│ ├── auth_routes.py
│ ├── api_client.py
│ └── chatbot_routes.py
│
├── templates
│ ├── login.html
│ ├── signup.html
│ ├── dashboard.html
│ └── chatbot.html
│
├── static
│ ├── css
│ │ └── style.css
│ │
│ └── js
│ ├── news.js
│ └── prediction.js
│
├── uploads
│
└── venv
```
---

# ⚙️ Tech Stack

### Backend
- Python
- Flask

### Frontend
- HTML
- CSS
- JavaScript
- Chart.js

### AI / ML
- HuggingFace Embeddings
- LangChain
- Ollama (Gemma 2B)

### Database
- MySQL

### APIs (Team Modules)
- Sentiment API (Port 5001)
- Stock Prediction API (Port 5002)

---

# 📦 Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Sanjeeban14/KGroww-Financial-AI_assistant.git
cd KGroww
```
### 2️⃣ Create Virtual Environment
```bash
python -m venv venv
```
Activate it:

Windows
```bash
venv\Scripts\activate
```
Mac / Linux
```bash
source venv/bin/activate
```
### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```
### 4️⃣ Setup MySQL Database

Create database:
```
CREATE DATABASE kgroww;

Create users table:

CREATE TABLE users (
id INT AUTO_INCREMENT PRIMARY KEY,
username VARCHAR(50),
email VARCHAR(100),
fullname VARCHAR(100),
password VARCHAR(255)
);
```
Update database credentials in:
```
config.py
```
Example:
```
MYSQL_HOST = "localhost"
MYSQL_USER = "root"
MYSQL_PASSWORD = "yourpassword"
MYSQL_DB = "kgroww"
```
## ▶️ Running the Project
### 1️⃣ Start Sentiment Server
```
python sentiment_app.py
```
Runs on:
```
http://localhost:5001
```
### 2️⃣ Start Prediction Server
```
python prediction_app.py
```
Runs on:
```
http://localhost:5002
```
3️⃣ Start Main KGroww Server
```
python app.py
```
Runs on:
```
http://localhost:5000
```
### 🖥️ Using the Application

- Open browser:
```
http://localhost:5000/dashboard
```

Use the following features:

🔍 Enter a stock symbol to predict prices (underway)

📰 View market sentiment news

📄 Upload financial documents

🤖 Ask questions using the chatbot