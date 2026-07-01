---
💊 RxEats AI
Explainable AI-Powered Clinical Food–Drug Interaction System

RxEats AI is an AI-powered clinical decision support system that analyzes food–drug interactions using a custom-built Knowledge Graph. The system provides explainable reasoning, interaction severity, clinical effects, recommendations, nutrient analysis, and visual reasoning paths to help users understand why a particular interaction occurs.

🚀 Live Demo

🌐 Hugging Face: https://huggingface.co/spaces/Maheshchandra26/rxeats-api

✨ Features

🍎 Food–Drug Interaction Analysis
🧠 Knowledge Graph Reasoning Engine
💊 Clinical Severity Assessment
🧬 Nutrient Detection
📊 Interactive Dashboard
🔗 Explainable AI Reasoning Path
🩺 Clinical Recommendations
⚡ FastAPI REST Backend
🎨 Streamlit Frontend
☁️ Docker Deployment on Hugging Face Spaces

System Architecture

User
   │
   ▼
Streamlit Frontend
   │
HTTP API
   │
FastAPI Backend
   │
Reasoning Engine
   │
Knowledge Graph
   │
Clinical Knowledge Base


🧠 Knowledge Graph Structure

The system models clinical knowledge using a heterogeneous knowledge graph.

Node Types

Food
Food Group
Nutrient
Drug
Mechanism
Clinical Explanation

Relationships

CONTAINS
BELONGS_TO
AFFECTS
HAS_MECHANISM
HAS_EXPLANATION

Technologies Used

Category	Technology
Language	Python
Backend	FastAPI
Frontend	Streamlit
Knowledge Graph	NetworkX
API	REST
Data	Pandas
Deployment	Docker
Hosting	Hugging Face Spaces
Version Control	Git & GitHub

⚙️ Installation
git clone https://github.com/maheshchandr26/RxEats.git

cd RxEats

pip install -r requirements.txt

uvicorn main:app --reload

Run the frontend

cd frontend

streamlit run app.py

📊 Example Analysis

Food

Spinach

Medication

Lisinopril

Output

Severity: High
Clinical Effect: Hyperkalemia Risk
Recommendation: Monitor Potassium Levels
AI Reasoning Path Generated
Knowledge Graph Visualization

🎯 Future Improvements

PDF Clinical Reports
Interactive Graph Visualization
Drug Auto-complete
Food Auto-complete
LLM-powered Clinical Summaries
Patient History
Electronic Health Record (EHR) Integration

👨‍💻 Author

Mahesh Chandra

M.Sc. Computer Science (Data Science)

Panjab University

GitHub: https://github.com/maheshchandr26

LinkedIn: www.linkedin.com/in/mahesh-chandra26

⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
---

Check out the configuration reference at https://huggingface.co/docs/hub/spaces-config-reference
