# AI-Powered LinkedIn Content Automation with n8n and AutoGen

## Project Overview

An end-to-end agentic AI automation system designed to generate, review, and prepare professional LinkedIn content through a coordinated multi-agent workflow.

The system integrates AutoGen-based AI agents, Azure OpenAI, n8n workflow orchestration, a FastAPI microservice, a Streamlit interface, and Slack-based human review. Docker-based deployment provides a modular and reproducible execution environment.

The project demonstrates how large language models, multi-agent collaboration, workflow automation, and human oversight can be integrated into a practical content automation system.

## Key Features

- AI-powered LinkedIn content generation
- Multi-agent collaboration using AutoGen
- Automated workflow orchestration using n8n
- Azure OpenAI integration
- REST API-based communication through FastAPI
- Interactive Streamlit user interface
- Slack-based human-in-the-loop review
- Confidence-based content review routing
- Structured audit logging in JSONL format
- Containerized deployment using Docker Compose
- Environment-based credential management

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| AutoGen | Multi-agent AI collaboration |
| Azure OpenAI | Large language model provider |
| FastAPI | Backend microservice and REST API |
| n8n | Workflow automation and orchestration |
| Streamlit | Interactive frontend |
| Slack API | Human review and notifications |
| Docker | Application containerization |
| Docker Compose | Multi-container service management |
| JSON / JSONL | Workflow configuration and audit logging |

## System Architecture

The application consists of three primary runtime services:

| Service | Responsibility | Port |
|---|---|---|
| Streamlit | User interface and content requests | 8501 |
| n8n | Workflow orchestration and review routing | 5678 |
| FastAPI | Multi-agent AI backend | 8000 |

Docker Compose coordinates the services within a shared container network.

```text
User
  |
  v
Streamlit Frontend
  |
  v
n8n Workflow Orchestrator
  |
  v
FastAPI Microservice
  |
  v
AutoGen Multi-Agent System
  |
  v
Azure OpenAI
  |
  v
Generated LinkedIn Content
  |
  v
n8n Review and Decision Routing
  |
  +----> Slack Human Review
  |
  +----> Content Preparation
```

The system also maintains structured audit records to support workflow traceability.

## Multi-Agent AI Backend

The backend is implemented using FastAPI and Microsoft's AutoGen framework.

The multi-agent architecture separates content-generation responsibilities into specialized AI tasks, enabling collaborative processing rather than relying on a single monolithic prompt.

Azure OpenAI provides the underlying language model capabilities. Model configuration and authentication are managed through environment variables.

## Workflow Orchestration

n8n serves as the orchestration layer, coordinating communication between the frontend, AI backend, and human review components.

The workflow supports:

- Receiving content-generation requests
- Invoking the FastAPI microservice
- Processing generated content
- Evaluating confidence-based review conditions
- Routing content for human review
- Preparing LinkedIn content for subsequent publishing

The exported workflow is available in the `n8n/` directory.

## Human-in-the-Loop Review

Slack integration provides a communication channel for human review of AI-generated content.

This approach supports responsible automation by allowing human oversight before content is considered ready for publication.

The project demonstrates content preparation and review routing. Live automated publishing to LinkedIn is not enabled by default.

## Audit Logging

The application includes a structured audit-logging mechanism for recording workflow executions and processing outcomes.

Runtime records are stored in JSONL format under:

```text
data/audit_logs/
```

Audit records can support debugging, execution monitoring, and workflow traceability.

Generated audit logs are excluded from version control to avoid publishing potentially sensitive runtime information.

## Project Structure

```text
ai-linkedin-content-automation/
├── backend/
│   ├── agents.py
│   ├── config.py
│   ├── main.py
│   ├── models.py
│   ├── logging_utils.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── app.py
│   └── Dockerfile
├── n8n/
│   └── Course 6 - AI Social Content Automation.json
├── data/
├── tests/
├── docker-compose.yml
├── env.example
├── .gitignore
└── README.md
```

## Installation and Configuration

### Prerequisites

- Git
- Docker
- Docker Compose
- Azure OpenAI account and model deployment
- Slack workspace and incoming webhook for Slack notifications

### 1. Clone the Repository

```bash
git clone https://github.com/RiseAgain11/ai-linkedin-content-automation.git
cd ai-linkedin-content-automation
```

### 2. Configure Environment Variables

Create a file named `.env` inside the `backend/` directory using the supplied `env.example` template.

Provide your own Azure OpenAI configuration:

```env
AZURE_OPENAI_API_KEY=
AZURE_OPENAI_ENDPOINT=
AZURE_OPENAI_DEPLOYMENT=
AZURE_OPENAI_MODEL=
AZURE_OPENAI_API_VERSION=
```

Never commit real credentials to version control.

### 3. Start the Application

From the project root, run:

```bash
docker compose up --build
```

### 4. Access the Services

| Service | Local URL |
|---|---|
| Streamlit frontend | http://localhost:8501 |
| FastAPI backend | http://localhost:8000 |
| FastAPI documentation | http://localhost:8000/docs |
| n8n workflow editor | http://localhost:5678 |

### 5. Configure the n8n Workflow

1. Open the n8n workflow editor.
2. Import the JSON workflow from the `n8n/` directory.
3. Review the workflow configuration and service endpoints.
4. Configure your own Slack incoming webhook securely.
5. Test the workflow before activating it.

The exported workflow is intentionally marked inactive by default.

### 6. Stop the Application

```bash
docker compose down
```

To preserve persistent n8n data, avoid using `docker compose down -v` unless volume deletion is intentional.

## Security and Responsible AI

The project incorporates the following security and responsible automation practices:

- Environment-based API credential management
- Exclusion of secret configuration files from version control
- Removal of private webhook credentials from the exported workflow
- Human review of AI-generated content
- Confidence-based review routing
- Structured execution logging
- Inactive workflow export to prevent unintended execution
- Separation of frontend, orchestration, and AI backend services

Users must configure their own credentials and review the workflow before enabling external integrations.

## Engineering Concepts Demonstrated

- Agentic AI system design
- Multi-agent orchestration
- Large language model integration
- Prompt-driven content generation
- Microservice architecture
- REST API development
- Workflow automation
- Human-in-the-loop AI
- Containerized application deployment
- Auditability and execution traceability
- Secure configuration management

## Potential Future Enhancements

- OAuth-based LinkedIn publishing
- Persistent database integration
- Advanced agent evaluation and monitoring
- Automated content quality assessment
- Content scheduling and publishing calendars
- Role-based access control
- CI/CD pipeline integration
- Cloud-native deployment
- Enhanced credential and secret management

## Project Background

This project was originally developed and submitted as part of the Microsoft–Simplilearn Agentic AI programme.

It demonstrates the practical integration of multi-agent artificial intelligence, workflow orchestration, API-based microservices, human oversight, and containerized software deployment.

## Author

**Monica Das**

GitHub: [RiseAgain11](https://github.com/RiseAgain11)