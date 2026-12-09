✈️ TripMate AI – Multi-Agent Travel Planner with LangGraph

An AI-powered travel planning application that transforms natural-language travel requests into structured, practical travel plans. Built using **LangGraph, LangChain, Groq, FastAPI, and PostgreSQL**, TripMate AI coordinates multiple specialized agents to research flights, discover hotels, generate personalized itineraries, and deliver a comprehensive travel recommendation.

## Project Overview

Planning a trip often requires switching between multiple websites, comparing flights, researching hotels, and creating itineraries manually.

TripMate AI simplifies this process through a multi-agent architecture. Users simply describe their travel requirements, and the AI workflow coordinates specialized agents to generate a complete travel plan.

## Key Features

- ✈️ Flight Search: Flight information retrieval using AviationStack API.
- 🏨 Hotel Research: Hotel discovery and web research using Tavily.
- 🤖 Multi-Agent AI:Specialized agents coordinated through LangGraph.
- 🗺️ Smart Itinerary Generation: AI-generated day-by-day travel plans.
- 🧠 LLM Integration: Natural-language reasoning and response generation using Groq.
- 🌐 Web Application: FastAPI backend with an interactive HTML, CSS, and JavaScript interface.
- 💾 Persistent Conversations: PostgreSQL-based conversation checkpointing.
- 💰 Budget-Aware Planning: Travel recommendations based on user requirements and budget.

## Multi-Agent Architecture

TripMate AI uses four specialized agents coordinated through a sequential LangGraph workflow.

1. Flight Agent
   - Retrieves flight-related information using AviationStack.
   - Processes the user's travel requirements.

2. **Hotel Agent**
   - Searches for hotel recommendations using Tavily.
   - Collects relevant accommodation information.

3. **Itinerary Agent**
   - Uses Groq LLM to generate a practical day-by-day itinerary.
   - Considers attractions, activities, travel time, and budget.

4. **Final Response Agent**
   - Combines flight, hotel, and itinerary information.
   - Generates a structured final travel recommendation.

### Workflow

```text
         User Travel Query
                 |
                 v
          Flight Agent
          (AviationStack)
                 |
                 v
           Hotel Agent
             (Tavily)
                 |
                 v
         Itinerary Agent
            (Groq LLM)
                 |
                 v
        Final Response Agent
            (Groq LLM)
                 |
                 v
        Complete Travel Plan
                 |
                 v
       PostgreSQL Checkpointing
```

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend API development |
| LangGraph | Multi-agent workflow orchestration |
| LangChain | LLM integration |
| Groq | LLM inference |
| PostgreSQL | Persistent conversation state |
| Tavily API | Hotel and web research |
| AviationStack API | Flight information |
| Jinja2 | HTML template rendering |
| HTML, CSS, JavaScript | Frontend development |

## 📁 Project Structure

```text
TripMate-AI/
│
├── app.py
├── backend.py
├── requirements.txt
├── .env
├── .gitignore
│
├── tools/
│   ├── flight_tool.py
│   └── tavily_tool.py
│
├── templates/
│   └── index.html
│
└── static/
    ├── script.js
    └── style.css
```

## ⚙️ Prerequisites

Before running the application, install:

- Python 3.10+
- PostgreSQL database
- Groq API key
- Tavily API key
- AviationStack API key

## 🔑 Environment Variables

Create a `.env` file in the project root directory.

```env
GROQ_API_KEY=your_groq_api_key

TAVILY_API_KEY=your_tavily_api_key

AVIATIONSTACK_API_KEY=your_aviationstack_api_key

DATABASE_URL=postgresql://username:password@host:5432/database_name

DEFAULT_ORIGIN_IATA=DAC
```

**Important:** Never upload your `.env` file or expose API keys on GitHub.

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Abhishekgowdahn/TripMate-AI--A-Multi-Agent-Travel-Planner-with-LangGraph.git
```

### 2. Navigate to the project directory

```bash
cd TripMate-AI--A-Multi-Agent-Travel-Planner-with-LangGraph
```

### 3. Create a virtual environment

```bash
python -m venv travel
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\travel\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source travel/bin/activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Configure environment variables

Create the `.env` file and add your API keys and PostgreSQL connection URL.

### 7. Run the application

```bash
python app.py
```

Alternatively, run using Uvicorn:

```bash
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

Open the application:

```text
http://127.0.0.1:8000/
```

FastAPI Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Application health check |
| POST | `/api/travel` | Submit a travel planning request |

### Example API Request

```bash
curl -X POST "http://127.0.0.1:8000/api/travel" \
-H "Content-Type: application/json" \
-d '{"message":"Plan a 3-day trip to Tokyo with a budget of $1200"}'
```

## 🔄 How It Works

1. The user submits a natural-language travel request through the web interface.
2. The Flight Agent retrieves relevant flight information.
3. The Hotel Agent researches accommodation options.
4. The Itinerary Agent generates a personalized travel itinerary.
5. The Final Response Agent combines all collected information into a structured travel plan.
6. LangGraph checkpointing with PostgreSQL maintains conversation state using thread IDs.

## 💡 Example User Query

```text
Plan a 5-day trip to Singapore.

Departure: Bangalore
Budget: ₹60,000
Travel preference: Budget-friendly
Include flights, hotels, tourist attractions,
local food recommendations, and a day-by-day itinerary.
```

## 🔐 Security

- Store API keys in environment variables.
- Keep `.env` out of version control.
- Use secure PostgreSQL connections.
- Never expose private credentials in frontend code.

## 🤝 Contributing

Contributions are welcome!

1. Fork this repository.
2. Create a new feature branch.
3. Implement your changes.
4. Commit and push your changes.
5. Submit a Pull Request.

## 👨‍💻 Author

**Abhishek Gowda H N**

AI/ML Developer | Python | LangGraph | Generative AI | Agentic AI

GitHub: [Abhishekgowdahn](https://github.com/Abhishekgowdahn)

Project Repository: [TripMate AI](https://github.com/Abhishekgowdahn/TripMate-AI--A-Multi-Agent-Travel-Planner-with-LangGraph)

## 📜 License

This project is open source. Add a LICENSE file to the repository to specify the license under which others may use and contribute to the project.

---

⭐ If you find TripMate AI useful, consider giving the repository a star!