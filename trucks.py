from packages import Package

class Truck:
    def __init__(self, id):
        self.id = id
        self.packages = []
        self.current_address = "Hub"
        self.mileage = 0
        self.current_time = 8 * 60
        self.status = "At Hub"

    def load_package(self, package):
        if len(self.packages) < 16:  # 16 packages max per truck
            self.packages.append(package)
            package.status = 'En Route'

    # Begin logic for The "Nearest Neighbor Algorithm"
    def deliver_packages(self, get_distance):
        while self.packages:
            nearest_package = min(
                self.packages,
                key=lambda package: get_distance(self.current_address, package.address)
            )
            distance_to_nearest = get_distance(self.current_address, nearest_package.address)

            if distance_to_nearest == float('inf'):
                print(f"Error: Couldn't find distance from {self.current_address} to {nearest_package.address}")
                return

            # Check for 140 mile limit
            if self.mileage + distance_to_nearest > 140:
                print("Returning to hub to stay within 140 miles limit.")
                self.return_to_hub(get_distance)
                self.packages.clear()
                return

            time_to_nearest = (distance_to_nearest / 18) * 60  # max speed is 18 mph
            self.current_time = int(self.current_time + time_to_nearest)
            self.mileage += distance_to_nearest
            nearest_package.deliver(self.current_time)

            self.current_address = nearest_package.address
            self.packages.remove(nearest_package)
            nearest_package.delivered = True  # Mark package as delivered

    def unload_package(self, package):
        self.packages.remove(package)

    def show_packages(self):
        if not self.packages:
            print(f"Truck {self.id} is currently empty and has returned to the hub.")
            return
        print(f"Packages on Truck {self.id}:")
        for package in self.packages:
            print(f"Package ID: {package.package_id}, Address: {package.address}, Deadline: {package.deadline}")

    def return_to_hub(self, get_distance):
        distance_to_hub = get_distance(self.current_address, "Hub")
        time_to_hub = distance_to_hub / 18 * 60
        self.current_time += time_to_hub
        self.current_address = "Hub"
        #self.mileage = 0
        print(f"Truck {self.id} has returned to the hub.")

    def update_status(self, status):
        self.status = status