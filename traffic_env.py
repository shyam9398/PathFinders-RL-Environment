import random

class TrafficEnv:
    def __init__(self):
        self.geofence_radius = 5
        self.reset()

    def reset(self):
        self.roads = {
            "North": random.randint(3, 10),
            "South": random.randint(3, 10),
            "East": random.randint(3, 10),
            "West": random.randint(3, 10)
        }

        self.emergency = random.choice(["North", "South", "East", "West"])
        self.distance = random.randint(9, 12)

        self.done = False
        self.alert_used = False

        return self.get_state()

    def get_state(self):
        return {
            "roads": self.roads,
            "emergency": self.emergency,
            "distance": self.distance,
            "in_geofence": self.distance <= self.geofence_radius
        }

    def step(self, action):
        reward = 0

        self.distance -= 1
        in_geofence = self.distance <= self.geofence_radius

        for r in self.roads:
            self.roads[r] += random.randint(0, 2)

        if action == "NS":
            for r in ["North", "South"]:
                if self.roads[r] > 0:
                    self.roads[r] -= 1
                    reward += 5

        elif action == "EW":
            for r in ["East", "West"]:
                if self.roads[r] > 0:
                    self.roads[r] -= 1
                    reward += 5

        elif action == "ALERT":
            for r in self.roads:
                self.roads[r] = max(0, self.roads[r] - 2)

            self.alert_used = True
            reward += 30

        reward -= sum(self.roads.values())

        if in_geofence:
            if not self.alert_used:
                reward -= 40

            if action == "NS" and self.emergency in ["North", "South"]:
                reward += 100
                self.done = True

            elif action == "EW" and self.emergency in ["East", "West"]:
                reward += 100
                self.done = True

            elif action != "ALERT":
                reward -= 30

        else:
            reward -= 5

        return self.get_state(), reward, self.done