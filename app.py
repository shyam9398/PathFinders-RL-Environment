from fastapi import FastAPI
from env.traffic_env import TrafficEnv

app = FastAPI()

@app.get("/")
def run_simulation():
    env = TrafficEnv()
    state = env.reset()

    result = []
    step = 1

    while not env.done:

        # ✅ ALWAYS inside loop
        current_distance = state["distance"]
        next_distance = current_distance - 1
        emergency = state["emergency"]
        roads = state["roads"]

        # 🟢 FAR
        if current_distance > env.geofence_radius + 2:
            mode = "Traffic Optimization"
            ns = roads["North"] + roads["South"]
            ew = roads["East"] + roads["West"]
            action = "NS" if ns > ew else "EW"
            message = "Managing normal traffic flow"

        # 🔴 ALERT (FIXED)
        elif next_distance <= env.geofence_radius and not env.alert_used:
            mode = "Geofence Entered → ALERT"
            action = "ALERT"
            message = "🚨 Alert sent to traffic police and public"

        # 🟡 APPROACH
        elif env.geofence_radius < current_distance <= env.geofence_radius + 2:
            mode = "Preparing for Ambulance"
            action = "NS" if emergency in ["North", "South"] else "EW"
            message = "Gradually prioritizing ambulance direction"

        # 🟣 FINAL
        else:
            mode = "Clearing Ambulance"
            action = "NS" if emergency in ["North", "South"] else "EW"
            message = "Providing green signal"

        # Apply action
        state, reward, done = env.step(action)

        result.append({
            "step": step,
            "mode": mode,
            "action": action,
            "distance": state["distance"],
            "message": message,
            "reward": reward
        })

        step += 1

    return {
        "final_status": "🚑 Ambulance Cleared Successfully",
        "flow": result
    }