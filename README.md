# 🌱 EcoSort AI
### AI-Powered Waste Classification, Recycling Intelligence and Resource Recovery Platform

EcoSort AI is a Generative AI-powered waste management platform that helps users identify waste, understand its recyclability, and receive intelligent disposal recommendations.

The platform integrates multiple Large Language Model (LLM) providers to improve classification reliability and provides AI verification, structured outputs, token tracking, and cost management.

## 🚀 Key Features

- **AI Waste Classification:** Classifies waste using text descriptions.
- **Image Classification:** Identifies waste from uploaded images using AI vision.
- **Multi-Provider LLM Integration:** Supports Gemini, Groq, and OpenRouter for text classification.
- **AI Verification:** Checks classification results for consistency and reliability.
- **Recycling Intelligence:** Provides recycling recommendations and safe handling instructions.
- **Structured AI Output:** Uses JSON responses and schema validation.
- **Token Usage Tracking:** Monitors input, output, and total token consumption.
- **Cost Management:** Tracks estimated AI usage costs and budget information.
- **Error Handling:** Handles provider failures and invalid AI responses.
- **Waste Management:** Supports materials, facilities, waste records, and recycling requests.

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Frontend | React, Vite, JavaScript, CSS |
| Backend | Python, FastAPI |
| Database | SQLite, SQLAlchemy |
| AI Integration | Gemini, Groq, OpenRouter |
| Data Validation | Pydantic |
| API Communication | REST API |
| Version Control | Git, GitHub |

## 🏗️ System Architecture

```text
                 USER
                   |
                   v
          React Frontend
                   |
                   v
           FastAPI Backend
                   |
          Input Validation
                   |
                   v
          AI Classification
                   |
       +-----------+-----------+
       |           |           |
       v           v           v
    Gemini       Groq      OpenRouter
       |           |           |
       +-----------+-----------+
                   |
                   v
          Response Processing
                   |
                   v
          JSON Schema Validation
                   |
                   v
           AI Verification
                   |
                   v
        Recycling Recommendations
                   |
                   v
          Database & Usage Tracking
                   |
                   v
            Frontend Results
```

## 📂 Project Structure

```text
EcoSort-AI/
│
├── backend/
│   ├── app/
│   │   ├── ai/
│   │   ├── api/
│   │   ├── database/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── utils/
│   │   ├── workflows/
│   │   └── main.py
│   │
│   └── tests/
│
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
│
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sivashankarosur-collab/EcoSort-AI-Recycling-Intelligence.git
cd EcoSort-AI-Recycling-Intelligence
```

### 2. Backend Setup

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Configure the required AI provider API keys using the environment variables expected by the backend configuration.

Start the backend:

```powershell
python -m uvicorn app.main:app --reload
```

Backend URL: `http://127.0.0.1:8000`

API documentation: `http://127.0.0.1:8000/docs`

### 3. Frontend Setup

Open another terminal:

```powershell
cd frontend
npm install
npm run dev
```

Frontend URL: `http://localhost:5173`

## 🔄 AI Classification Workflow

1. User enters a waste description or uploads an image.
2. Backend validates the input.
3. The selected AI provider processes the request.
4. AI generates a structured classification response.
5. Pydantic validates the response against the required schema.
6. Verification logic checks the classification.
7. Recycling rules generate disposal recommendations.
8. The system records usage and token information.
9. Results are displayed on the frontend.

## 🔐 Environment Variables

API keys must be configured securely in the backend environment.

**Never commit API keys, passwords, or `.env` files to GitHub.**

## 🧪 Testing

Run backend tests from the backend directory:

```powershell
python -m pytest
```

## 🌍 Project Objective

EcoSort AI aims to encourage responsible waste disposal, improve recycling awareness, support resource recovery, and make waste classification more accessible through Generative AI.

## 👨‍💻 Developer

**Sivashankar**

B.Tech – Computer Science and Engineering (Generative AI)

Lovely Professional University

---

*EcoSort AI — Waste less. Live greener. 🌱*
