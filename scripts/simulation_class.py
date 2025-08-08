class Battery:
    def __init__(self, name, capacity_data):
        self.name = name
        self.capacity_data = capacity_data
        self.current_cycle = 0

    def degrade_by_data(self):
        if self.current_cycle < len(self.capacity_data):
            capacity = self.capacity_data[self.current_cycle]
            print(f"Cycle {self.current_cycle}: SOH = {capacity:.2f}%")
            self.current_cycle += 1
            return capacity
        else:
            print("🔋 All cycles completed.")
            return None
        

