# 🚀 NexHireAI – AI-Powered Job Portal

NexHireAI is a web-based job portal designed to connect job seekers with recruiters. It provides job searching, job posting, application management, and an AI-powered Career Assistant that helps users with career guidance, interview preparation, technical skills, and resume improvement.

The project is built using Python Flask, SQL Server, HTML, CSS, JavaScript, and a locally running AI model through Ollama.

## ✨ Features

### 👤 Job Seeker
- User Registration and Login
- Profile Management
- Browse and Search Jobs
- Apply for Jobs
- Track Applications
- Job Search Filtering

### 🏢 Recruiter
- Recruiter Registration and Login
- Post Job Vacancies
- Manage Job Posts
- View Applicants
- Recruiter Dashboard

### 🤖 AI Career Assistant
- AI-powered career guidance
- Interview preparation assistance
- Python and SQL learning guidance
- Resume improvement suggestions
- Job search advice
- Technical skill recommendations
- Interactive chatbot interface
- Local AI inference using Ollama
- Powered by Llama 3.2

## 🛠️ Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- Flask
- Flask REST APIs

### Database
- Microsoft SQL Server
- pyodbc

### Artificial Intelligence
- Ollama
- Llama 3.2 (1B)

### Tools
- Visual Studio Code
- Git
- GitHub
- SQL Server Management Studio

## 🏗️ Project Architecture

```text
User
 │
 ▼
Frontend
HTML + CSS + JavaScript
 │
 ▼
Flask Backend
 │
 ├── Job Portal Features
 │
 ├── SQL Server Database
 │
 └── AI Chat API (/api/chat)
          │
          ▼
        Ollama
          │
          ▼
      Llama 3.2
          │
          ▼
    AI Response
```

## 📂 Project Structure

```text
NexHireAI/
│
├── app.py
├── requirements.txt
├── .gitignore
├── test_ollama.py
│
├── static/
│   └── landing.css
│
├── templates/
│   ├── landing.html
│   ├── ai_assistant.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── profile.html
│   ├── post_job.html
│   ├── my_applications.html
│   └── view_applicants.html
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/nikhi199/NexHireAI.git
```

### 2. Navigate to the Project Folder

```bash
cd NexHireAI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure SQL Server

Configure your SQL Server connection in `app.py` according to your local SQL Server installation.

Ensure that the required database and tables are created.

### 7. Install Ollama

Download and install Ollama:

https://ollama.com/

### 8. Download the AI Model

Run the following command:

```bash
ollama pull llama3.2:1b
```

### 9. Start Ollama

Ensure Ollama is running locally.

### 10. Run the Flask Application

```bash
python app.py
```

### 11. Open the Application

Visit:

```text
http://127.0.0.1:5000
```

## 🤖 AI Career Assistant

The AI Career Assistant is integrated into NexHireAI using Ollama and the Llama 3.2 model.

The chatbot sends user messages to a Flask API endpoint:

```text
/api/chat
```

The Flask backend communicates with Ollama locally and returns the generated response to the frontend.

### AI Workflow

1. User enters a question in the chatbot.
2. JavaScript sends the message to Flask.
3. Flask sends the prompt to Ollama.
4. Llama 3.2 generates a response.
5. Flask returns the AI response.
6. The chatbot displays the response.

## 🔒 Privacy & AI

The AI chatbot runs locally using Ollama. User prompts are processed by the local AI model rather than requiring an external hosted AI API for chatbot inference.

## 📌 Future Enhancements

- AI-powered resume analysis
- Personalized career roadmaps
- AI mock interview system
- Improved chatbot conversation memory
- Job recommendation system
- Resume-based job matching
- Recruiter analytics dashboard
- Enhanced job filtering
- Improved UI/UX

## 👨‍💻 Developer

**Nikhil Pramod Gole**

Bachelor of Science in Information Technology

Interested in:
- Python Development
- SQL & Database Development
- Artificial Intelligence
- Data Engineering

## ⭐ Support

If you find this project interesting, consider giving the repository a ⭐ on GitHub!

**GitHub Repository:**

https://github.com/nikhi199/NexHireAI
