from fastapi import FastAPI
from pydantic import BaseModel
from env.traffic_env import TrafficEnv

app = FastAPI()

env = TrafficEnv()

# Request model
class ActionRequest(BaseModel):
    action: str

# 🟢 RESET ENVIRONMENT
@app.post("/reset")
def reset():
    state = env.reset()
    return {
        "state": state
    }

# 🔵 STEP FUNCTION
@app.post("/step")
def step(req: ActionRequest):
    state, reward, done = env.step(req.action)

    return {
        "state": state,
        "reward": reward,
        "done": done
    }

# 🟣 OPTIONAL (for browser testing)
@app.get("/")
def home():
    return {"message": "Smart Ambulance RL Environment Running"}
