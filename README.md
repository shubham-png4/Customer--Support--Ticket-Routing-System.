# AI-Powered Customer Support Ticket Router

An intermediate-level multi-agent AI system built using **CrewAI** and Python. This project automates the sorting, prioritizing, and drafting of responses for customer service tickets.

## 🚀 How It Works
1. **Classifier Agent:** Reads incoming customer text, analyzes intent/sentiment, and categorizes it (Technical, Billing, General Inquiry) along with its urgency rating.
2. **Responder Agent:** Evaluates the classification metrics and drafts a custom tailored, professional email response automatically.

## 📂 Project Structure
* `config/` - Contains the YAML file defining the AI agents' behavior.
* `src/` - Contains the core application code divided into agent definitions, tasks, and the main orchestration file.

## 🛠️ Setup Instructions
1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/ai-ticket-router.git](https://github.com/YOUR_USERNAME/ai-ticket-router.git)
   cd ai-ticket-router
[![Python Version](https://img.shields.io/badge/python-3.10%20%7C%203.11-blue.svg)](https://www.python.org/)
[![Framework](https://img.shields.io/badge/framework-CrewAI-red.svg)](https://github.com/joaomdmoura/crewai)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

An enterprise-ready, multi-agent AI framework built using **CrewAI** and Python. This project simulates an automated IT/Customer Support Helpdesk. It ingests unorganized customer communications, classifies them based on sentiment and intent, determines organizational priority, and automatically generates tailored responses.

---

## 🏗️ System Architecture & Workflow

The system uses a sequential multi-agent architecture where the state and data outputs from the first pipeline phase are seamlessly injected into the context of the second phase.

```text
[ Incoming Raw Ticket ] 
         │
         ▼
 ┌────────────────────────────────────────────────────────┐
 │ 1. Ticket Classifier Agent                             │
 │    - Reads unstructured text data                      │
 │    - Determines Type: [Technical, Billing, General]    │
 │    - Assesses Priority Level: [High, Medium, Low]      │
 └───────────────────────┬────────────────────────────────┘
                         │
                         ▼  (Structured JSON Context Passed)
 ┌────────────────────────────────────────────────────────┐
 │ 2. Response Drafting Agent                             │
 │    - Reviews Classification Metadata & Urgency         │
 │    - Extracts Core Customer Problem                    │
 │    - Drafts Context-Aware, Empathetic Reply Template   │
 └───────────────────────┬────────────────────────────────┘
                         │
                         ▼
[ Final Markdown Email Draft Generated ]