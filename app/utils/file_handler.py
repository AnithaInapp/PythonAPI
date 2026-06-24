import csv


def export_customers(customers, filename="exports/customers.csv"):

    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["ID", "Name", "Email", "Phone"])

        for customer in customers:
            writer.writerow([
                customer.id,
                customer.name,
                customer.email,
                customer.phone
            ])