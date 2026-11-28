# Multi-Agent_AI_Travel_Planner
This is AI-powered multi-agent travel planner built with LangGraph where 4 AI agents collaborate to search flights and hotels, generate personalized itineraries, and create complete trip plans using Streamlit, Groq openai/gpt 120b, Tavily, and PostgreSQL.

The system uses 4 AI agents that work together to plan a complete trip automatically.

## Features
-🤖 4 specialised LangGraph agents: Flight, Hotel, Itinerary, Final
-🎯 Trip preferences: origin, travelers, budget, style, interests, start date
-🔍 Real-time hotel and sightseeing search via Tavily
-✈️ Flight lookup via AviationStack
-🧠 Memory using PostgreSQL
-📊 Metrics: agents run, LLM calls, total time
-⬇️ Export as Markdown or printable HTML
-📚 Past plans viewer
## Tech Stack
-LangGraph
-LangChain
-Groq
-openai/gpt-oss-120b
-PostgreSQL
-Streamlit
-Tavily API
-AviationStack API
## Build Project
### Step 1: Create Python Environment
Open the terminal inside the project folder and run:

	python -m venv langgraph_env3
### Step 2: Install Dependencies
Run the following command:

	pip install langgraph langchain langchain-openai langchain-groq langchain-community langchain-tavily psycopg[binary] psycopg_pool python-dotenv tavily-python requests streamlit

	pip install -U "psycopg[binary,pool]"  langgraph-checkpoint-postgres
### Step 3: Install PostgreSQL
Download and install PostgreSQL: https://www.postgresql.org/download/


### Step 4: Create Database
Open PostgreSQL and run:

CREATE DATABASE langgraph_memory_demo;

### Step 5: Setup .env File
Create a .env file inside the project folder.

Add the following keys:

GROQ_API_KEY=your_groq_api_key

TAVILY_API_KEY=your_tavily_api_key

AVIATIONSTACK_API_KEY=your_aviationstack_api_key

DATABASE_URL=postgresql://postgres:postgres@localhost:5432/langgraph_memory_demo

### Step 6: Get API Keys
Get Groq API Key
https://console.groq.com

Get Tavily API Key
https://tavily.com

Get AviationStack API Key
https://aviationstack.com

### Step 7: Run the Application
Run Multi-Agent System in Terminal
	python main.py
This will test the multi-agent system through the terminal.

Run Streamlit Web App
	streamlit run frontend.py
This will launch the Multi-Agent AI web application.

#### Example Prompt
Plan a complete 7 days europe trip including flights, hotels and sightseeing under 12 lakhs.

### Project Workflow
Flight Agent searches flights
Hotel Agent searches hotels
Itinerary Agent creates travel plan
Final Agent combines everything together
PostgreSQL stores conversation memory
