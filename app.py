from fastapi import FastAPI
from pydantic import BaseModel
from env.traffic_env import TrafficEnv

app = FastAPI()
env = TrafficEnv()

class ActionRequest(BaseModel):
    action: str

@app.post("/reset")
def reset():
    return {"state": env.reset()}

@app.post("/step")
def step(req: ActionRequest):
    state, reward, done = env.step(req.action)
    return {
        "state": state,
        "reward": reward,
        "done": done
    }

@app.get("/")
def home():
    return {"message": "Smart Ambulance RL Running"}
