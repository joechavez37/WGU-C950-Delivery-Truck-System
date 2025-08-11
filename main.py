'''
Joseph Chavez
Student ID: 001307283
C950 - WGUPS Routing Program
'''

from packages import Package
from hashtable import HashTable
from trucks import Truck
from datetime import datetime
import csv

# Read and store distance data from the CSV file
def read_distance_table(file_path):
    distance_data = {}
    with open(file_path, newline='') as csvfile:
        reader = csv.reader(csvfile)
        address_ids = next(reader)[1:]
        for row in reader:
            from_address_id = row[0]
            for to_address_id, distance in zip(address_ids, row[1:]):
                if distance:
                    distance_data[(from_address_id, to_address_id)] = float(distance)
    return distance_data

distance_data = read_distance_table('distance_table.csv')

# Read and store address data from the CSV file
def read_address_file(file_path):
    address_data = {}
    with open(file_path, newline='') as csvfile:
        reader = csv.reader(csvfile)
        next(reader)  # Skip header
        for row in reader:
            address_id, address = row
            address_data[address_id] = address
    return address_data

address_data = read_address_file('Address_File.csv')

# Function to start package deliveries
def start_deliveries(trucks, package_hash_table, current_time, get_distance):
    print(f"Starting deliveries with current time: {current_time} minutes past midnight.")

    available_drivers = 2  # Only allow two drivers at a time

    for truck in trucks:
        update_time(truck, 0)
        print(f"Truck {truck.id} is at hub with time {truck.current_time}")

    # Update package 9's address
    correct_package_9_address(package_hash_table, current_time)

    for truck in trucks:
        # Skip Truck 2 if it's before 9:05 AM
        if truck.id == 2 and current_time < 545:
            print("Truck 2 will wait until 9:05 AM to start.")
            continue

        if available_drivers > 0:
            if truck.id != 3:
                print(f"Sending out Truck {truck.id}")
                truck.update_status("Out for Delivery")
                update_time_and_deliver([truck], get_distance)
                available_drivers -= 1
                print(f"Truck {truck.id} returned to hub with time {truck.current_time}")
                available_drivers += 1  # Truck returned, so increment back the available drivers

        # Update the current_time here based on trucks 1 and 2's return time
        return_times = [truck.current_time for truck in trucks if truck.id != 3]
        current_time = max(return_times)
        available_drivers = 2  # Resetting to 2 as trucks 1 and 2 are back

        # Update Truck 2's current time to 9:05 AM if it hasn't left yet
        truck_2 = next(truck for truck in trucks if truck.id == 2)
        if truck_2.current_time < 545:
            print("Setting Truck 2's time to 9:05 AM.")
            truck_2.current_time = 545

    print(f"Available drivers before sending Truck 3: {available_drivers}")

    # Now send out Truck 3
    truck_3 = next(truck for truck in trucks if truck.id == 3)
    print(f"Checking Truck 3 with current time {current_time}")
    print(f"Available drivers: {available_drivers}")
    print(f"Truck 3 Status Before: {truck_3.status}")

    print(f"Current time before sending Truck 3: {current_time}")

    if available_drivers > 0:
        if current_time < 620:  # 10:20 AM
            print("Waiting to send out Truck 3 until after 10:20 AM")
            current_time = 620  # Set to 10:20 AM
            global_current_time = 620  # <-- Update this to
        print(f"Sending out Truck 3 at {current_time} minutes past midnight")
        truck_3.current_time = current_time  # <-- Add this line here
        truck_3.update_status("Out for Delivery")
        print(f"Truck 3 Status After: {truck_3.status}")
        update_time_and_deliver([truck_3], get_distance)
        print(f"Truck {truck_3.id} returned to hub with time {truck_3.current_time}")
    else:
        print("Not sending out Truck 3")

    # Check if all packages are delivered
    all_delivered = all(
        package.status == 'delivered' for package in package_hash_table.table if package is not None
    )
    if all_delivered:
        print("All packages have been delivered.")
        for truck in trucks:
            truck.return_to_hub(get_distance)
            truck.update_status("At Hub")
        show_truck_mileage(trucks)

# Adding reverse routes to distance_data
for (addr1, addr2), distance in distance_data.copy().items():
    distance_data[(addr2, addr1)] = distance

# Function to get distance between two addresses
def get_distance(address1, address2):
    # Lookup address IDs
    address_id1 = [k for k, v in address_data.items() if v == address1][0]
    address_id2 = [k for k, v in address_data.items() if v == address2][0]
    return distance_data.get((address_id1, address_id2), float('inf'))

# Function to update time and deliver packages for trucks
def update_time_and_deliver(trucks, get_distance):
    for truck in trucks:
        print(f"Starting deliveries for Truck {truck.id} at {truck.current_time}")
        print(f"Inside update_time_and_deliver for Truck {truck.id}")
        truck.deliver_packages(get_distance)
        print(f"Finishing deliveries for Truck {truck.id} at {truck.current_time}")

# Package #9 has an incorrect address
# Correct the address and ship once the time hits 10:20 am
def correct_package_9_address(package_hash_table, current_time):
    if current_time >= 620:  # 10:20 am
        print("Updating the address of Package 9.")
        package_9 = package_hash_table.search('9')
        package_9.address = "410 S State St"
        package_9.zipcode = "84111"
        package_9.update_status("At Hub")
        print(f"Updated address for package 9 at {current_time} ")
        return True
    return False

# Function to update time for a truck
def update_time(truck, minutes):
    truck.current_time += minutes

# Function to show the total mileage for all trucks
def show_truck_mileage(trucks):
    for truck in trucks:
        print(f"Debug: Truck {truck.id} final mileage is {truck.mileage}.")
    total_mileage = sum(truck.mileage for truck in trucks)
    print(f"Total Mileage: {total_mileage} miles")

global_current_time = 0  # store current time globally

# Function to load packages onto the truck with fixed assignments
def load_truck_with_fixed_assignments(truck, package_table):
    global global_current_time
    # Define packages for each truck
    # The packages are loaded based on the constraints within the package_data.csv
    truck1_packages = ['1', '13', '14', '15', '16', '19', '20', '29', '30', '34', '37', '40', '31']
    truck2_packages = ['3', '6', '25', '28', '32', '36', '38', '18', '26', '27', '33', '35', '39', '24']
    truck3_packages = ['2', '4', '5', '7', '8', '9', '10', '11', '12', '17', '21', '22', '23']

    # Determine which package list to use based on the truck ID
    if truck.id == 1:
        package_ids = truck1_packages
    elif truck.id == 2:
        package_ids = truck2_packages
    elif truck.id == 3:
        package_ids = list(truck3_packages)
        if global_current_time >= 620:
            package_ids.append('9')
    else:
        print("Unknown Truck ID")
        return

    # Load the packages onto the truck
    for package_id in package_ids:
        package = package_table.search(package_id)
        if package:
            truck.load_package(package)

# Function to show undelivered packages, if there are any.
def show_undelivered_packages(trucks):
    undelivered_packages = []

    for truck in trucks:
        for package in truck.packages:
            if not package.delivered:
                undelivered_packages.append(package)

    if undelivered_packages:
        print("Packages that have not been delivered yet:")
        for package in undelivered_packages:
            print(f"Package ID: {package.package_id}, Address: {package.address}")
    else:
        print("All packages have been delivered.")

# Function to show packages delivered within a specific timeframe
def show_packages_delivered_within_timeframe(package_hash_table, start_time, end_time):
    print(f"\nPackages delivered between {start_time} and {end_time}:")
    for package in package_hash_table.table:
        if package is not None:
            if package.delivery_time is not None and start_time <= package.delivery_time <= end_time:
                hours, minutes = divmod(package.delivery_time, 60)
                print(f"Package {package.package_id} was delivered at {hours:02d}:{minutes:02d}")

# Function to show status of packages with constraints
def show_packages_with_deadlines_status(package_hash_table):
    package_ids_with_restraints = ['1', '6', '13', '14', '15', '16', '20', '25', '28', '29', '30', '31', '32', '34', '37', '40']
    print("\nPackages with constraints:")
    for package_id in package_ids_with_restraints:
        package = package_hash_table.search(package_id)
        if package:
            print(f"Package ID: {package.package_id}")
            print(f"Delivery Status: {package.status}")
            print(f"Package Notes: {package.notes}")
            if package.delivery_time is not None:
                hours, minutes = divmod(package.delivery_time, 60)
                print(f"Delivery Time: {hours:02d}:{minutes:02d}")
            else:
                print("Delivery Time: Not delivered yet")

# -------MAIN PROGRAM----------
if __name__ == "__main__":
    package_hash_table = HashTable(100)
    package_hash_table.load_packages('package_data.csv')

    trucks = [Truck(i) for i in range(1, 4)]  # Creating 3 trucks

    current_time = 8 * 60  # 8:00 a.m. start time

    # Load the packages onto the trucks
    for truck in trucks:
        load_truck_with_fixed_assignments(truck, package_hash_table)

    # Show UI
    while True:
        print("\nOptions:")
        print("1. Start deliveries")
        print("2. Show package status and info")
        print("3. Show undelivered packages")
        print("4. Show the total mileage for each truck combined")
        print("5. Show packages delivered within a timeframe")
        print("6. Status of packages with deadlines")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            global_current_time = current_time
            start_deliveries(trucks, package_hash_table, current_time, get_distance)
        elif choice == '2':
            package_id = input("Enter the package ID: ")
            package_hash_table.show_package_info(package_id)
        elif choice == '3':
            show_undelivered_packages(trucks)
        elif choice == '4':
            show_truck_mileage(trucks)
        elif choice == '5':
            start_time_str = input("Enter the start time (HH:MM): ")
            end_time_str = input("Enter the end time (HH:MM): ")

            start_time_parts = start_time_str.split(":")
            end_time_parts = end_time_str.split(":")

            start_time = int(start_time_parts[0]) * 60 + int(start_time_parts[1])
            end_time = int(end_time_parts[0]) * 60 + int(end_time_parts[1])

            show_packages_delivered_within_timeframe(package_hash_table, start_time, end_time)
        elif choice == '6':  # New case here
            show_packages_with_deadlines_status(package_hash_table)
        elif choice == '7':
            break
        else:
            print("Invalid choice. Try again.")