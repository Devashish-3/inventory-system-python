# Inventory & Sales Tracking System (Python CLI)

## 📌 Overview
This project is a simple Inventory and Sales Tracking System designed to simulate how a manufacturing company like Hawkins manages stock, tracks product sales, and monitors inventory levels.

It is implemented using Python with a JSON file acting as a lightweight database.

---

## 🎥 Demo Video
https://www.youtube.com/watch?v=zGwvOhZCXJw

## 🎯 Business Use Case
In a manufacturing or distribution environment:
- Products must be tracked in real-time
- Sales should reduce inventory automatically
- Low stock situations must be identified early
- Management needs visibility into inventory value

This system replicates these core operations in a simplified way.

---

## 🚀 Features
- Add new product (ID, name, quantity, price)
- View complete inventory
- Update stock levels
- Delete products
- Record sales (auto stock deduction)
- Low stock alert system
- Total inventory value calculation

---

## ⚙️ How It Works
- Data is stored in a JSON file (`inventory.json`)
- The program loads data into memory
- User interacts via a CLI menu
- Changes are saved back to the JSON file

---

## 💡 Why This Project is Useful for IT/System Roles
- Demonstrates understanding of data handling
- Simulates backend system logic
- Shows CRUD operations (Create, Read, Update, Delete)
- Implements basic business automation
- Focuses on system design rather than UI

---

## ▶️ How to Run
1. Install Python
2. Run:
   ```bash
   python main.py

## 🎥 Demo

Below is a sample run of the system:

===== Inventory System =====
1. Add Product
2. View Products
...

Example:
- Added product: Pressure Cooker
- Recorded sale: 5 units
- Stock updated automatically