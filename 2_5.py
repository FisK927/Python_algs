import csv
import json

with open("files/customers.json", encoding="UTF-8") as f:
    customers = json.load(f)

result = {
    str(c["id"]): {"orders_quantity": 0, "orders_completed": 0}
    for c in customers
}

true_status = {"completed", "cancelled", "pending"}

with open("files/orders.csv", encoding="UTF-8") as f:
    for order in csv.DictReader(f):
        cust_id = order["customer_id"]
        status = order["status"]

        if cust_id in result and status in true_status:
            result[cust_id]["orders_quantity"] += 1
            if status == "completed":
                result[cust_id]["orders_completed"] += 1

with open("files/data.json", "w", encoding="UTF-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=4)
