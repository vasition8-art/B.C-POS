# B.C POS - BlackCelestial Developers Point of Sale System

## Overview
B.C POS is a comprehensive Flask-based Point of Sale system developed by BlackCelestial Developers. It features role-based access control, robust inventory management, detailed sales and expense tracking, mixed payment options (Cash + M-Pesa), professional receipt generation, and automated Excel export. The system aims to provide a streamlined and efficient solution for retail operations, focusing on accurate profit calculation and detailed record-keeping.

## User Preferences
The user prefers clear, concise communication. They value iterative development and expect the agent to ask for confirmation before implementing significant changes or making architectural decisions. The user also requests that the agent prioritizes features that enhance business intelligence and operational efficiency, such as improved reporting and automated tasks. The agent should avoid making changes to the folder `Z` and the file `Y`.

## System Architecture

### UI/UX Decisions
The system utilizes Bootstrap 5 for a responsive and modern interface, incorporating custom B.C POS branding and a favicon for a professional appearance. Templates are built using Jinja2, ensuring dynamic content rendering and consistent design across the application.

### Technical Implementations
The core application is built with Python 3.11 and Flask 3.1.2. Authentication is handled by Flask-Login with secure password hashing via Werkzeug. Data persistence is managed using SQLite. For Excel exports, OpenPyxl is integrated, and Gunicorn serves the application in production environments.

### Feature Specifications
- **User Management**: Admin and Employee roles with distinct access levels.
- **Product Management**: CRUD operations for products, including image uploads and tracking of both selling and buying prices for accurate profit calculation.
- **Stock Management**: Real-time inventory tracking with low stock alerts.
- **Expense Tracking**: Record daily and recurring expenses, with support for receipt image uploads and active/inactive toggling for recurring expenses.
- **Sales Interface**: A shopping cart system for multi-item sales, product search, and a visual product catalog.
- **Enhanced Checkout**: Supports mixed payments (Cash + M-Pesa), requires M-Pesa transaction codes when applicable, and offers an option to print professional receipts.
- **Professional Receipts**: Auto-generated unique receipt numbers (RCP-YYYYMMDD-XXXXX), branded, printable receipts with full transaction details.
- **Sales History**: Employees can view their sales history, filter by date range, and reprint past receipts.
- **Profit Calculation**: An enhanced formula: `Profit = (Total Selling Price) - (Total Buying Cost) - (Total Expenses)`.
- **Excel Export**: Daily sales data exportable to `.xlsx` format, including payment details.

### System Design Choices
The application follows a modular structure with clear separation of concerns, reflected in its project layout (e.g., `app.py`, `templates/`, `static/`). The database schema is designed to support detailed sales, product, user, and expense data. It includes specific fields for M-Pesa transaction codes, receipt numbers, and debtor tracking. The system is configured for seamless deployment on Replit, using Gunicorn for production scalability.

## External Dependencies
- **Backend Framework**: Flask (Python)
- **Authentication**: Flask-Login, Werkzeug
- **Database**: SQLite (local file-based)
- **Frontend Framework**: Bootstrap 5, Bootstrap Icons
- **Excel Generation**: OpenPyxl
- **WSGI Server**: Gunicorn (for production deployment)