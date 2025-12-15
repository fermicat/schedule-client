# schedule-client



## run agent in local
run in each terminal
```
uv run uvicorn services.flights_agent.agent:a2a_app --host 127.0.0.1 --port 8001
uv run uvicorn services.hotels_agent.agent:a2a_app --host 127.0.0.1 --port 8002
uv run uvicorn services.activities_agent.agent:a2a_app --host 127.0.0.1 --port 8003
uv run uvicorn services.budget_agent.agent:a2a_app --host 127.0.0.1 --port 8004
```

sanity check:
```
curl http://127.0.0.1:8001/.well-known/agent-card.json
```

# run protocol
```
cd agents
uv run adk web --port 8000
```

Open `http://localhost:8000` 
Start with something like `Plan a 5-day Hawaii trip in June for 2 people, budget $7000, departing from SFO.`

