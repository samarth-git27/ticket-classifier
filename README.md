# 🎫 AI Ticket Classifier

> **An AI-powered ticket classification API built with FastAPI, OpenAI,
> SQLAlchemy and SQLite.**

![Python](https://img.shields.io/badge/Python-3.13-blue?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Framework-009688?style=flat-square&logo=fastapi)
![OpenAI](https://img.shields.io/badge/OpenAI-LLM-black?style=flat-square&logo=openai)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=flat-square&logo=sqlite)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

------------------------------------------------------------------------

## 📌 Overview

AI Ticket Classifier automatically classifies customer support emails
into predefined categories using a Large Language Model (LLM). It
enriches the prediction with business rules such as priority, assigned
team, and recommended action before storing everything in SQLite.

------------------------------------------------------------------------

## ✨ Features

-   AI-powered email classification
-   FastAPI REST API
-   OpenAI integration
-   SQLAlchemy ORM
-   SQLite database
-   Swagger UI
-   Confidence score
-   Business-rule engine
-   Automatic team assignment
-   Input validation using Pydantic

------------------------------------------------------------------------

# 🏗️ Architecture

``` mermaid
flowchart TD
A[Incoming Email]
B[FastAPI]
C[Prompt Builder]
D[OpenAI]
E[Category + Confidence]
F[Business Rules]
G[(SQLite)]
H[JSON Response]

A-->B
B-->C
C-->D
D-->E
E-->F
F-->G
G-->H
```

------------------------------------------------------------------------

# 📂 Project Structure

``` text
ticket-classifier/
├── app/
│   ├── classifier.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── priority.py
│   ├── prompts.py
│   ├── routes.py
│   ├── schemas.py
│   └── services/
│       └── llm_service.py
├── storage/
├── requirements.txt
├── README.md
└── .env
```

------------------------------------------------------------------------

## ⚙️ Tech Stack

  Component    Technology
  ------------ ------------
  Backend      FastAPI
  AI           OpenAI
  ORM          SQLAlchemy
  Database     SQLite
  Validation   Pydantic
  Server       Uvicorn
  Language     Python

------------------------------------------------------------------------

# 🚀 Installation

``` bash
git clone https://github.com/yourusername/ticket-classifier.git
cd ticket-classifier

python -m venv .venv

# Windows
.venv\Scripts\activate

pip install -r requirements.txt
```

Create `.env`

``` env
OPENAI_API_KEY=your_api_key
```

Run

``` bash
python -m uvicorn app.main:app --reload
```

Open Swagger:

    http://127.0.0.1:8000/docs

------------------------------------------------------------------------

# 📡 API

## Health Check

`GET /`

``` json
{
  "status":"success",
  "message":"Ticket Classifier API is running."
}
```

## Classify Ticket

`POST /api/v1/classify`

Request

``` json
{
  "email_id":"1001",
  "title":"Unable to unlock my locker",
  "body":"The app says access denied."
}
```

Response

``` json
{
  "email_id":"1001",
  "category":"Locker Access Issue",
  "priority":"High",
  "assigned_team":"Operations",
  "recommended_action":"Investigate locker access",
  "confidence":0.98
}
```

------------------------------------------------------------------------

# 🧠 Classification Pipeline

``` mermaid
sequenceDiagram
participant User
participant API
participant LLM
participant Rules
participant DB

User->>API: POST Email
API->>LLM: Classification Prompt
LLM-->>API: Category + Confidence
API->>Rules: Apply Business Rules
Rules-->>API: Priority + Team + Action
API->>DB: Save Ticket
DB-->>API: Stored Record
API-->>User: JSON Response
```

------------------------------------------------------------------------

# 📊 Ticket Categories

  Category               Priority
  ---------------------- ----------
  Security Concern       Critical
  Locker Access Issue    High
  Locker Damage          High
  Payment & Billing      Medium
  Booking Issue          Medium
  KYC / Verification     Medium
  Complaint / Feedback   Low
  General Inquiry        Low

------------------------------------------------------------------------

# 🗄️ Database

Each processed ticket stores:

-   Email ID
-   Title
-   Body
-   Category
-   Confidence
-   Priority
-   Assigned Team
-   Recommended Action
-   Status
-   Timestamp

------------------------------------------------------------------------

# 🛣️ Roadmap

-   JWT Authentication
-   PostgreSQL Support
-   Docker Deployment
-   Unit Tests
-   CI/CD
-   Admin Dashboard
-   Analytics
-   Monitoring

------------------------------------------------------------------------

# 🤝 Contributing

1.  Fork the repository.
2.  Create a feature branch.
3.  Commit your changes.
4.  Push your branch.
5.  Open a Pull Request.

------------------------------------------------------------------------

# 📄 License

Licensed under the MIT License.

------------------------------------------------------------------------

## 👨‍💻 Author

Built as an AI engineering project using FastAPI, OpenAI, SQLAlchemy,
and SQLite.
