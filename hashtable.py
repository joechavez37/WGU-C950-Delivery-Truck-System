from packages import Package
from datetime import datetime

class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size

    def hash_function(self, key):
        if isinstance(key, Package):
            key = key.package_id
        return int(key) % self.size

    def insert(self, package):
        index = self.hash_function(package.package_id)
        while self.table[index] is not None:
            index = (index + 1) % self.size
        self.table[index] = package

    def search(self, package_id):
        index = self.hash_function(package_id)
        while self.table[index] is not None:
            if self.table[index].package_id == package_id:
                return self.table[index]
            index = (index + 1) % self.size
        return None

    def load_packages(self, filename):
        import csv
        with open(filename, 'r') as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                package = Package(*row)
                self.insert(package)

    def show_package_info(self, package_id):
      package = self.search(package_id)
      if package:
          print(f"Package ID: {package.package_id}")
          print(f"Address: {package.address}")
          print(f"Deadline: {package.deadline}")
          print(f"City: {package.city}")
          print(f"Zip Code: {package.zip_code}")
          print(f"Weight: {package.weight}")
          print(f"Status: {package.status}")
          if package.delivery_time is not None:
              hours, minutes = divmod(package.delivery_time, 60)
              print(f"Delivery Time: {hours:02d}:{minutes:02d}")
          else:
              print("Delivery Time: Not delivered yet")
      else:
          print("Package not found.")

