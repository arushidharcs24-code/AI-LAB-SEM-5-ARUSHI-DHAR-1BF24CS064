"""A vacuum agent remembers the last known status of each room."""
class VacuumAgent:
    def __init__(self):
        self.model = {"A": "Unknown", "B": "Unknown"}

    def choose_action(self, location, status):
        self.model[location] = status
        if status == "Dirty":
            self.model[location] = "Clean"  # Suction succeeds in this simulation.
            return "Suck"
        if all(value == "Clean" for value in self.model.values()):
            return "Stop"
        return "Right" if location == "A" else "Left"


if __name__ == "__main__":
    agent = VacuumAgent()
    rooms = {"A": "Clean", "B": "Dirty"}
    location = "A"
    while True:
        action = agent.choose_action(location, rooms[location])
        print(f"{location} is {rooms[location]} -> {action}; model: {agent.model}")
        if action == "Stop":
            break
        if action == "Suck":
            rooms[location] = "Clean"
        else:
            location = "B" if action == "Right" else "A"
    print("Final rooms:", rooms)
