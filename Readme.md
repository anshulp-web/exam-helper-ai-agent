# 🎓 Azure AI Agents - Exam Helper for CBSE 10th Students

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Azure AI Foundary | Agent Service](https://img.shields.io/badge/Azure-OpenAI-purple)

## 🧠 Project Overview
This project is a **FastAPI-based Azure AI Agent API** designed to assist **CBSE Class 10 students** with **exam preparation**.  
It uses **Azure AI Foundry’s multi-agent architecture** to provide subject-wise study assistance, generate quizzes, and help students revise key concepts effectively.

### 🏗️ Agents Overview
The system consists of **three intelligent agents** created using **Azure AI Foundry**:

| Agent Name | Purpose |
|-------------|----------|
| 🧭 **Exam Helper (Main Agent)** | Acts as the central assistant that interacts with users and coordinates responses from other agents. |
| 📘 **Question Bank Agent** | Provides a curated list of top 60 important questions for each subject. |
| 🧩 **Quiz Maker Agent** | Creates customized quizzes based on selected subjects or topics for quick revision. |

---

## 🚀 Features
- ✅ **Multi-Agent Coordination** – Designed with Azure AI Foundry, enabling interaction between multiple agents.
- 🧑‍🏫 **Student-Focused Design** – Covers **Mathematics, Science, Social Science, English, Hindi**, and **Computer Applications**.
- 💬 **Contextual Chat Interface** – Powered by **FastAPI** and **Azure AI SDK**, allowing real-time conversation.
- 🔐 **User Thread Management** – Each student’s chat session is maintained using a unique `thread_id`.
- ☁️ **Environment-based Configuration** – Uses `.env` for managing Azure credentials securely.
- ⚡ **JWT Ready (Planned)** – Extendable with authentication for secure usage.
- 🧾 **API Response Format** – Clean, structured JSON responses ideal for integration with web or mobile apps.

---

## 🧩 Tech Stack

| Layer | Technology |
|-------|-------------|
| **Framework** | FastAPI |
| **AI Platform** | Azure AI Foundry |
| **SDK** | azure-ai-projects, azure-ai-agents |
| **Auth** | Azure Identity (DefaultAzureCredential) |
| **Environment** | Python 3.10+, dotenv |
| **Deployment** | Uvicorn Server / Azure App Service |

---

## 📂 Project Structure
📦 azure-ai-agents
├── app.py # Main FastAPI application
├── .env # Environment variables (not pushed to Git)
├── requirements.txt # Python dependencies
└── README.md # Project documentation


---

## 🧰 API Endpoint

### 🔹 POST `/chat`
Handles user chat messages and interacts with the Azure AI Agent.

#### 📥 Request Body
```json
{
  "user_id": "student_001",
  "user_message": "Make a quiz for Science"
}
```

## 📤 Response Example
```json
{
  "thread_id": "1234-xyz",
  "messages": [
    {
      "role": "user",
      "text": "Give me important questions for Science"
    },
    {
      "role": "assistant",
      "text": "Here are the top 10 Science questions to prepare for your CBSE Class 10 exam..."
    }
  ]
}
```

## 🧾 Installation & Setup
```bash
git clone https://github.com/yourusername/azure-ai-exam-helper.git
cd azure-ai-exam-helper
```

## Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Mac/Linux
venv\Scripts\activate     # On Windows
```

## Install Dependencies
```bash
pip install -r requirements.txt
```

## Setup .env File
```bash
END_POINT=<your_azure_ai_endpoint>
AGENT_ID=<your_main_agent_id>
```

## Run the application
```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

## 🌟 Future Enhancements

🔒 Integrate JWT Authentication

📊 Add Student Performance Tracking

🧠 Include Adaptive Learning Recommendations

🌍 Deploy to Azure App Service with managed identity and HTTPS


---

<p align="center">
  <img src="assets/ai-exam-helper-banner.png" alt="AI Exam Helper - Powered by Azure" width="100%">
</p>


