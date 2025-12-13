<p align="center">
  <img src="https://img.shields.io/github/repo-size/CHINNIGOKULRAMSAI/SMS_Spam_NLP?style=for-the-badge" />
  <img src="https://img.shields.io/github/stars/CHINNIGOKULRAMSAI/SMS_Spam_NLP?style=for-the-badge" />
  <img src="https://img.shields.io/github/forks/CHINNIGOKULRAMSAI/SMS_Spam_NLP?style=for-the-badge" />
  <img src="https://img.shields.io/github/issues/CHINNIGOKULRAMSAI/SMS_Spam_NLP?style=for-the-badge" />
  <img src="https://img.shields.io/github/last-commit/CHINNIGOKULRAMSAI/SMS_Spam_NLP?style=for-the-badge" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi" />
  <img src="https://img.shields.io/badge/Machine%20Learning-NLP-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker" />
  <img src="https://img.shields.io/badge/Azure-Deployed-0078D4?style=for-the-badge&logo=microsoftazure" />
</p>


# 🛡️ SMS-Guard-AIG

### AI-Powered SMS Spam Detection System

<p align="center">
  <img src="https://img.shields.io/badge/AI-NLP-blueviolet?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Backend-FastAPI-teal?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Deployment-Azure-blue?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Container-Docker-informational?style=for-the-badge"/>
</p>

<p align="center">
  🚀 <b>Live App:</b>  
  <a href="https://sms-guard-aig.azurewebsites.net" target="_blank">
    https://sms-guard-aig.azurewebsites.net
  </a>
</p>

<p align="center">
  📘 <b>API Docs:</b>  
  <a href="https://sms-guard-aig.azurewebsites.net/docs" target="_blank">
    Swagger UI
  </a>
</p>

---

## 📌 Project Overview

**SMS-Guard-AIG** is an **end-to-end Machine Learning NLP application** that detects whether an SMS message is **SPAM or HAM** in real time.

The system is designed with **production-grade architecture**, containerized using **Docker**, and deployed on **Microsoft Azure App Service**.

---

## ✨ Key Features

* 🔍 **Real-time SMS Spam Detection**
* 🧠 **NLP-based Text Classification**
* 📊 **Confidence Score Visualization**
* ⚡ **FastAPI High-Performance Backend**
* 🐳 **Dockerized for Consistent Deployment**
* ☁️ **Cloud-Deployed on Azure**
* 🎨 **Modern & Responsive UI**
* 📘 **Interactive Swagger API Docs**

---

## 🧠 Tech Stack

| Layer            | Technology                     |
| ---------------- | ------------------------------ |
| Language         | Python 3.10                    |
| ML / NLP         | Scikit-Learn, TF-IDF           |
| Backend          | FastAPI                        |
| Frontend         | HTML, Tailwind CSS, JavaScript |
| Containerization | Docker                         |
| Cloud            | Azure App Service              |
| API Docs         | Swagger (FastAPI)              |

---

## 🏗️ System Architecture

```
User (Browser)
      ↓
Frontend UI (HTML + Tailwind)
      ↓
FastAPI Backend
      ↓
TF-IDF Vectorizer
      ↓
ML Classification Model
      ↓
Prediction (SPAM / HAM)
```

---

## 📂 Project Structure

```
sms-guard-aig/
│
├── src/
│   ├── components/
│   │   ├── data_ingestion.py
│   │   ├── data_transformation.py
│   │   └── model_trainer.py
│   │
│   ├── pipeline/
│   │   ├── train_pipeline.py
│   │   └── predict_pipeline.py
│   │
│   ├── exception.py
│   ├── logger.py
│   └── utils.py
│
├── static/
│   ├── style.css
│   └── script.js
│
├── templates/
│   └── index.html
│
├── artifacts/
│   ├── model.pkl
│   └── vectorizer.pkl
│
├── main.py
├── Dockerfile
├── requirements.txt
└── README.md
```

---

## 🚀 How It Works

1️⃣ User enters an SMS message
2️⃣ Text is cleaned & vectorized (TF-IDF)
3️⃣ ML model predicts **SPAM / HAM**
4️⃣ Confidence score is returned
5️⃣ Result displayed instantly in UI

---

## 🧪 Example

**Input**

```
Congratulations! You have won a free prize. Call now!
```

**Output**

```
SPAM ✅ (Confidence: 94%)
```

---

## 🐳 Docker Support

This project is fully containerized.

```bash
docker build -t sms-guard-aig .
docker run -p 8000:8000 sms-guard-aig
```

---

## ☁️ Azure Deployment

Deployed using:

* Azure Container Registry (ACR)
* Azure App Service (Linux)
* Docker Image Pull

Live Production URL:

```
https://sms-guard-aig.azurewebsites.net
```

---

## 🏆 Why This Project Stands Out

✅ End-to-End ML lifecycle
✅ Production-ready deployment
✅ Cloud + Docker experience
✅ Clean architecture
✅ Recruiter-grade presentation

---

## 📈 Future Enhancements

* 🔐 Authentication (JWT)
* 🗂️ SMS History (Database)
* 📊 Analytics Dashboard
* 🤖 Model Versioning
* 🔁 CI/CD Pipeline

---

## 👤 Author

**Gokul**
📎 GitHub: [https://github.com/CHINNIGOKULRAMSAI](https://github.com/CHINNIGOKULRAMSAI)
💼 Domain: Machine Learning | NLP | MLOps

---

## ⭐ If you like this project

Give it a ⭐ on GitHub — it motivates more production-grade work!
