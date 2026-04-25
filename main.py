import json
import os

FILE_NAME = "inventory.json"

# -------------------------------
# Load data from JSON file
# -------------------------------
def load_data():
    if not os.path.exists(FILE_NAME):
        return {"products": []}
    
    with open(FILE_NAME, "r") as file:
        return json.load(file)

# -------------------------------
# Save data to JSON file
# -------------------------------
def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

# -------------------------------
# Add new product
# -------------------------------
def add_product():
    data = load_data()
    
    product_id = input("Enter Product ID: ")
    
    # Check duplicate ID
    for product in data["products"]:
        if product["id"] == product_id:
            print("Product ID already exists!")
            return

    name = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    price = float(input("Enter Price: "))

    new_product = {
        "id": product_id,
        "name": name,
        "quantity": quantity,
        "price": price
    }

    data["products"].append(new_product)
    save_data(data)

    print("Product added successfully!")

# -------------------------------
# View all products
# -------------------------------
def view_products():
    data = load_data()

    if not data["products"]:
        print("No products available.")
        return

    print("\n--- Inventory ---")
    for product in data["products"]:
        print(f"ID: {product['id']}, Name: {product['name']}, Qty: {product['quantity']}, Price: {product['price']}")

# -------------------------------
# Update product quantity
# -------------------------------
def update_quantity():
    data = load_data()
    product_id = input("Enter Product ID: ")

    for product in data["products"]:
        if product["id"] == product_id:
            new_qty = int(input("Enter new quantity: "))
            product["quantity"] = new_qty
            save_data(data)
            print("Quantity updated!")
            return

    print("Product not found!")

# -------------------------------
# Delete product
# -------------------------------
def delete_product():
    data = load_data()
    product_id = input("Enter Product ID to delete: ")

    for product in data["products"]:
        if product["id"] == product_id:
            data["products"].remove(product)
            save_data(data)
            print("Product deleted!")
            return

    print("Product not found!")

# -------------------------------
# Record a sale
# -------------------------------
def record_sale():
    data = load_data()
    product_id = input("Enter Product ID: ")
    qty_sold = int(input("Enter quantity sold: "))

    for product in data["products"]:
        if product["id"] == product_id:
            if product["quantity"] >= qty_sold:
                product["quantity"] -= qty_sold
                save_data(data)
                print("Sale recorded!")
            else:
                print("Not enough stock!")
            return

    print("Product not found!")

# -------------------------------
# Low stock alert
# -------------------------------
def low_stock_alert():
    data = load_data()
    threshold = int(input("Enter threshold: "))

    print("\n--- Low Stock Products ---")
    found = False
    for product in data["products"]:
        if product["quantity"] < threshold:
            print(f"{product['name']} (Qty: {product['quantity']})")
            found = True

    if not found:
        print("No low stock items.")

# -------------------------------
# Total inventory value
# -------------------------------
def total_inventory_value():
    data = load_data()
    total = 0

    for product in data["products"]:
        total += product["quantity"] * product["price"]

    print(f"Total Inventory Value: ₹{total}")

# -------------------------------
# Main menu
# -------------------------------
def main():
    while True:
        print("\n===== Inventory System =====")
        print("1. Add Product")
        print("2. View Products")
        print("3. Update Quantity")
        print("4. Delete Product")
        print("5. Record Sale")
        print("6. Low Stock Alert")
        print("7. Total Inventory Value")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            view_products()
        elif choice == "3":
            update_quantity()
        elif choice == "4":
            delete_product()
        elif choice == "5":
            record_sale()
        elif choice == "6":
            low_stock_alert()
        elif choice == "7":
            total_inventory_value()
        elif choice == "8":
            print("Exiting system...")
            break
        else:
            print("Invalid choice!")

# Run program
if __name__ == "__main__":
    main()