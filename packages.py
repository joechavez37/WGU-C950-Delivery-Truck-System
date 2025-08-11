class Package:
    def __init__(self, package_id, address, city, state, zip_code, deadline, weight, notes):
        self.package_id = package_id
        self.address = address
        self.city = city
        self.state = state
        self.zip_code = zip_code
        self.deadline = deadline
        self.weight = weight
        self.notes = notes
        self.status = "at the hub"
        self.delivery_time = None
        self.delivered = False

    def deliver(self, current_time):
        self.status = "delivered"
        self.delivery_time = int(current_time)
        hours, minutes = divmod(self.delivery_time, 60)
        print(f"Package {self.package_id} has been delivered at {hours:02d}:{minutes:02d}.")

    def update_status(self, status, time=None):
        self.status = status
        self.delivery_time = time

    def update_address(self, new_address, city, state, zip_code):
        self.address = new_address
        self.city = city
        self.state = state
        self.zip_code = zip_code