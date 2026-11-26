import json
import os
FILE_NAME = "data.json"
# Initial sample data (synthetic data)
default_data = {
    "services": [
        {"id": 1, "name": "Web Development", "category": "IT"},
        {"id": 2, "name": "Python Training", "category": "Training"},
        {"id": 3, "name": "PCB Design", "category": "Electronics"}
    ],
    "programs": [
        {"id": 1, "name": "Python Internship", "type": "Internship"},
        {"id": 2, "name": "Web Development Course", "type": "Training"}
    ],
    "customers": [
        {"id": 1, "name": "Ananya", "email": "ananya@example.com"},
        {"id": 2, "name": "Rahul", "email": "rahul@example.com"}
    ],
    "inquiries": [
        {
            "id": 1,
            "customer": "Ananya",
            "category": "Training",
            "service": "Python Training",
            "program": "Python Internship",
            "message": "Interested in Python training",
            "status": "Pending"
        }
    ]
}


# Load data from JSON file
def load_data():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                data = json.load(file)

            for key in default_data:
                if key not in data or not isinstance(data[key], list):
                    data[key] = []

            return data

        except (json.JSONDecodeError, OSError):
            print("Data file could not be read. Loading sample data.")

    return default_data.copy()


data = load_data()


# Save data into JSON file
def save_data():
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)
    except OSError:
        print("Error: Unable to save data.")


# Generate unique ID
def generate_id(records):
    if not records:
        return 1
    return max(item["id"] for item in records) + 1


# Display records
def display_records(records):
    if not records:
        print("\nNo records found.")
        return

    for record in records:
        print(record)


# Add a service
def add_service():
    name = input("Enter service name: ").strip()
    category = input("Enter service category: ").strip()

    if not name or not category:
        print("Name and category cannot be empty.")
        return

    data["services"].append({
        "id": generate_id(data["services"]),
        "name": name,
        "category": category
    })

    save_data()
    print("Service added successfully!")


# Add a technology program
def add_program():
    name = input("Enter program name: ").strip()
    program_type = input("Enter program type: ").strip()

    if not name or not program_type:
        print("Fields cannot be empty.")
        return

    data["programs"].append({
        "id": generate_id(data["programs"]),
        "name": name,
        "type": program_type
    })

    save_data()
    print("Program added successfully!")


# Add a customer
def add_customer():
    name = input("Enter customer name: ").strip()
    email = input("Enter customer email: ").strip()

    if not name or not email or "@" not in email:
        print("Enter a valid name and email.")
        return

    data["customers"].append({
        "id": generate_id(data["customers"]),
        "name": name,
        "email": email
    })

    save_data()
    print("Customer added successfully!")


# Add customer inquiry
def add_inquiry():
    customer = input("Enter customer name: ").strip()
    category = input("Enter category: ").strip()
    service = input("Enter service name: ").strip()
    program = input("Enter program name: ").strip()
    message = input("Enter inquiry message: ").strip()

    if not all([customer, category, service, program, message]):
        print("All fields are required.")
        return

    customers = [c["name"].lower() for c in data["customers"]]
    services = [s["name"].lower() for s in data["services"]]
    programs = [p["name"].lower() for p in data["programs"]]

    if customer.lower() not in customers:
        print("Customer not found. Add the customer first.")
        return

    if service.lower() not in services:
        print("Service not found. Add the service first.")
        return

    if program.lower() not in programs:
        print("Program not found. Add the program first.")
        return

    data["inquiries"].append({
        "id": generate_id(data["inquiries"]),
        "customer": customer,
        "category": category,
        "service": service,
        "program": program,
        "message": message,
        "status": "Pending"
    })

    save_data()
    print("Inquiry added successfully!")


# Search and filter inquiries
def search_inquiries():
    keyword = input(
        "Search by service, program, category or status: "
    ).strip().lower()

    results = []

    for inquiry in data["inquiries"]:
        searchable = (
            inquiry["service"] + " " +
            inquiry["program"] + " " +
            inquiry["category"] + " " +
            inquiry["status"] + " " +
            inquiry["customer"]
        ).lower()

        if keyword in searchable:
            results.append(inquiry)

    print("\nSearch Results:")
    display_records(results)


# Update inquiry status
def update_status():
    try:
        inquiry_id = int(input("Enter inquiry ID: "))

        for inquiry in data["inquiries"]:
            if inquiry["id"] == inquiry_id:
                status = input(
                    "Enter status (Pending/In Progress/Completed): "
                ).strip().title()

                if status not in ["Pending", "In Progress", "Completed"]:
                    print("Invalid status.")
                    return

                inquiry["status"] = status
                save_data()
                print("Inquiry status updated!")
                return

        print("Inquiry ID not found.")

    except ValueError:
        print("Please enter a valid numeric ID.")


# Generate business reports
def generate_report():
    print("\n========== BUSINESS REPORT ==========")
    print("Total Services:", len(data["services"]))
    print("Total Programs:", len(data["programs"]))
    print("Total Customers:", len(data["customers"]))
    print("Total Inquiries:", len(data["inquiries"]))

    print("\nInquiry Status Report:")

    for status in ["Pending", "In Progress", "Completed"]:
        count = sum(
            1 for item in data["inquiries"]
            if item["status"] == status
        )
        print(status + ":", count)

    print("=====================================")


# Main menu
def main():
    while True:
        print("\n================================")
        print(" VEDA TECHNOLOGY MANAGEMENT SYSTEM")
        print("================================")
        print("1. Add Service")
        print("2. View Services")
        print("3. Add Technology Program")
        print("4. View Programs")
        print("5. Add Customer")
        print("6. View Customers")
        print("7. Add Customer Inquiry")
        print("8. View Inquiries")
        print("9. Search and Filter Inquiries")
        print("10. Update Inquiry Status")
        print("11. Generate Business Report")
        print("12. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                add_service()
            elif choice == 2:
                display_records(data["services"])
            elif choice == 3:
                add_program()
            elif choice == 4:
                display_records(data["programs"])
            elif choice == 5:
                add_customer()
            elif choice == 6:
                display_records(data["customers"])
            elif choice == 7:
                add_inquiry()
            elif choice == 8:
                display_records(data["inquiries"])
            elif choice == 9:
                search_inquiries()
            elif choice == 10:
                update_status()
            elif choice == 11:
                generate_report()
            elif choice == 12:
                save_data()
                print("Thank you for using the system!")
                break
            else:
                print("Invalid choice. Select 1 to 12.")

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()
