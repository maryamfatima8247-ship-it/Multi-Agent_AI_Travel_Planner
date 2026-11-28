# Multi-Agent_AI_Travel_Planner
This is AI-powered multi-agent travel planner built with LangGraph where 4 AI agents collaborate to search flights and hotels, generate personalized itineraries, and create complete trip plans using Streamlit, Groq openai/gpt 120b, Tavily, and PostgreSQL.

The system uses 4 AI agents that work together to plan a complete trip automatically.

## Features
- 🤖 4 specialised LangGraph agents: Flight, Hotel, Itinerary, Final
- 🎯 Trip preferences: origin, travelers, budget, style, interests, start date
- 🔍 Real-time hotel and sightseeing search via Tavily
- ✈️ Flight lookup via AviationStack
- 🧠 Memory using PostgreSQL
- 📊 Metrics: agents run, LLM calls, total time
- ⬇️ Export as Markdown or printable HTML
- 📚 Past plans viewer
## Tech Stack
- LangGraph
- LangChain
- Groq
- openai/gpt-oss-120b
- PostgreSQL
- Streamlit
- Tavily API
- AviationStack API
#### Example Prompt
Plan a complete 7 days europe trip including flights, hotels and sightseeing under 12 lakhs.

### Project Workflow
- Flight Agent searches flights
- Hotel Agent searches hotels
- Itinerary Agent creates travel plan
- Final Agent combines everything together
- PostgreSQL stores conversation memory
