# Pharmacy Management System

A comprehensive pharmacy management system built with Python using Object-Oriented Programming (OOP) principles. This application features role-based access control, inventory management, sales tracking, and a graphical user interface.

## Features

- **Role-Based Access Control**: Three user roles with different permissions
  - **Manager**: Full access including user management and sales reports
  - **Pharmacist**: Product management and sales operations
  - **Intern**: Limited access (stock control only)
  
- **Product Management**: 
  - Manage different product types (Drugs, Over-the-Counter products, General products)
  - Track inventory levels with low stock notifications
  - Product categorization and detailed information

- **Sales Management**:
  - Record sales transactions
  - Generate sales reports
  - Track daily sales statistics

- **User Management** (Manager only):
  - Add, view, and delete users
  - Assign roles and permissions

- **Database Integration**: SQLite database for data persistence

- **GUI Interface**: User-friendly graphical interface built with PyQt

## OOP Concepts Implemented

- **Polymorphism**: `save_to_db` methods in Product class hierarchy
- **Static Methods**: `from_db` method in Product class
- **Abstract Classes**: `can_view_reports` abstract method in User class
- **Inheritance**: User hierarchy (Manager, Pharmacist, Intern) and Product hierarchy (Drug, OvertheCounter, Product)

## Project Structure

```
Proje/
├── authentication.py      # User authentication logic
├── DatabaseManager.py     # Database operations
├── Product.py            # Product classes (Product, Drug, OvertheCounter)
├── User.py               # User classes (Manager, Pharmacist, Intern)
├── store.py              # Store operations
├── main.py               # Main application entry point
├── LoginScreen.py        # GUI login screen
├── Dashboard.py          # Main dashboard
├── Sales.py              # Sales management
├── StockManagement.py    # Stock control
├── ManageUsers.py        # User management interface
└── functions.py          # Utility functions
```

## Requirements

- Python 3.x
- PyQt5 (for GUI)
- SQLite3 (included with Python)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/murattahayavas/Pharmacy-Management-System.git
cd Pharmacy-Management-System
```

2. Install required packages:
```bash
pip install PyQt5
```

3. Run the application:
```bash
cd Proje
python main.py
```

## Default Test Users

For testing purposes, the following users are available:

- **Taha** (Manager) - Password: `123`
- **Alice** (Pharmacist) - Password: `111`
- **Bob** (Intern) - Password: `000`

> **Note**: These passwords are for testing only. In a production environment, passwords should be hashed and stored securely.

## Usage

1. Launch the application
2. Login with your credentials
3. Navigate through the menu based on your role permissions:
   - View sales reports (if authorized)
   - Manage products and inventory
   - Process sales transactions
   - Manage users (Manager only)

## Database

The application uses SQLite database (`new.db`) to store:
- User information and credentials
- Product inventory
- Sales records

## Development Notes

- This project was designed with input from pharmacy students to ensure realistic functionality
- The system implements real-world role restrictions (e.g., interns can only perform stock control)
- Database schema supports multiple product types with appropriate relationships

## License

This project is created for educational purposes as part of an Object-Oriented Programming course.

## Author

Murat Taha Yavaş

---

**Repository**: [Pharmacy-Management-System](https://github.com/murattahayavas/Pharmacy-Management-System)

