::: {align="center"}
# 🎫 AI Ticket Classifier

### *Intelligent Email Ticket Classification API powered by FastAPI, OpenAI & SQLite*

```{=html}
<p align="center">
```
`<img src="https://img.shields.io/badge/Python-3.13-blue?style=for-the-badge&logo=python"/>`{=html}
`<img src="https://img.shields.io/badge/FastAPI-0.115-009688?style=for-the-badge&logo=fastapi"/>`{=html}
`<img src="https://img.shields.io/badge/OpenAI-LLM-black?style=for-the-badge&logo=openai"/>`{=html}
`<img src="https://img.shields.io/badge/SQLAlchemy-ORM-red?style=for-the-badge"/>`{=html}
`<img src="https://img.shields.io/badge/SQLite-Database-blue?style=for-the-badge&logo=sqlite"/>`{=html}
`<img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge"/>`{=html}
```{=html}
</p>
```
A production-style REST API that automatically classifies incoming
customer support emails using an LLM and enriches them with
deterministic business rules such as priority, assigned team, and
recommended action.
:::

------------------------------------------------------------------------

# ✨ Features

-   🤖 AI-powered email classification
-   ⚡ FastAPI REST API
-   🗄 SQLite persistence
-   🧠 OpenAI integration
-   📦 SQLAlchemy ORM
-   ✅ Pydantic validation
-   📊 Confidence score
-   🚦 Business-rule based priority
-   👥 Automatic team assignment
-   📖 Interactive Swagger UI

------------------------------------------------------------------------

# 🏗 Architecture

``` text
Client
   │
   ▼
FastAPI
   │
   ├─────────────► OpenAI
   │                 │
   │◄────────────────┘
   │
Business Rules
   │
SQLite Database
   │
API Response
```

------------------------------------------------------------------------

# 📂 Project Structure

``` text
ticket-classifier/
│
├── app/
│   ├── main.py
│   ├── routes.py
│   ├── classifier.py
│   ├── priority.py
│   ├── prompts.py
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   └── services/
│       └── llm_service.py
│
├── storage/
├── requirements.txt
├── README.md
└── .env
```

------------------------------------------------------------------------

# 🛠 Tech Stack

  Layer        Technology
  ------------ -------------
  Backend      FastAPI
  AI           OpenAI API
  ORM          SQLAlchemy
  Database     SQLite
  Validation   Pydantic
  Server       Uvicorn
  Language     Python 3.13

------------------------------------------------------------------------

# 🚀 Installation

``` bash
git clone https://github.com/yourusername/ticket-classifier.git
cd ticket-classifier
python -m venv .venv
```

Activate environment

Windows

``` powershell
.venv\Scripts\activate
```

Install dependencies

``` bash
pip install -r requirements.txt
```

Create `.env`

``` env
OPENAI_API_KEY=your_api_key_here
```

Run

``` bash
python -m uvicorn app.main:app --reload
```

------------------------------------------------------------------------

# 📡 API

## Health

    GET /

Response

``` json
{
  "status":"success",
  "message":"Ticket Classifier API is running."
}
```

## Classify Ticket

    POST /api/v1/classify

Example

``` json
{
  "email_id":"1001",
  "title":"Unable to unlock my locker",
  "body":"The app says access denied."
}
```

Example Response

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

# 🧠 AI Workflow

``` mermaid
flowchart TD

A[Incoming Email]
B[Prompt Builder]
C[OpenAI]
D[Category + Confidence]
E[Business Rules]
F[SQLite]
G[JSON Response]

A-->B
B-->C
C-->D
D-->E
E-->F
F-->G
```

------------------------------------------------------------------------

# 📊 Category Mapping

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

# 📖 Swagger

    http://127.0.0.1:8000/docs

------------------------------------------------------------------------

# 🔮 Future Improvements

-   JWT Authentication
-   PostgreSQL
-   Docker Support
-   CI/CD
-   Unit Tests
-   Kubernetes Deployment
-   Admin Dashboard
-   Analytics

------------------------------------------------------------------------

# 🤝 Contributing

Fork the repository.

Create a feature branch.

Commit your changes.

Open a Pull Request.

------------------------------------------------------------------------

# 📜 License

This project is released under the MIT License.

------------------------------------------------------------------------

::: {align="center"}
### ⭐ If you found this project useful, consider giving it a star!

Built with ❤️ using **FastAPI**, **OpenAI**, **SQLite**, and **Python**.
:::
