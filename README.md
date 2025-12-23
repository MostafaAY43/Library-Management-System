# **Bookstore Management System - Backend**

## **📋 Project Overview**
A complete backend system for a bookstore management application with MySQL database, Python services, and comprehensive business logic.

## **🎯 Status: Backend Complete - Ready for Frontend Integration**

---

## **🏗️ System Architecture**

### **Database Schema**
```
├── User (Base entity)
│   ├── Customer (extends User)
│   └── Admin (extends User)
├── Book
│   ├── Author (M:N relationship)
│   └── Publisher
├── Orders
│   ├── Sales_Order (Customer purchases)
│   └── Purchase_Order (Restocking from publishers)
└── Cart (Temporary storage)
```

### **Technology Stack**
- **Database**: MySQL 8.0+
- **Backend**: Python 3.8+
- **Driver**: mysql-connector-python 8.1.0
- **Environment**: python-dotenv

---

## **📁 Project Structure**

```
backend/
├── db/
│   ├── __init__.py
│   ├── connection.py          # Database connection management
│   └── schema.sql            # Complete database schema (TODO)
├── queries/
│   ├── __init__.py
│   ├── book_queries.py
│   ├── order_queries.py
│   ├── report_queries.py     # All analytics queries
│   └── user_queries.py
├── services/
│   ├── __init__.py
│   ├── admin_service.py      # Admin operations
│   ├── customer_service.py   # Customer operations
│   └── shared_service.py     # Shared functionality
├── main.py                   # Example usage
├── requirements.txt
├── .env.example
└── README.md
```

---

## **⚙️ Setup Instructions**

### **1. Prerequisites**
```bash
# Install MySQL (if not installed)
# Ubuntu/Debian:
sudo apt-get install mysql-server

# macOS:
brew install mysql

# Windows: Download from mysql.com
```

### **2. Database Setup**
```bash
# Start MySQL service
sudo systemctl start mysql  # Linux
# or
brew services start mysql   # macOS

# Login to MySQL
mysql -u root -p

# Create database
CREATE DATABASE bookstore_db;
USE bookstore_db;
```

### **3. Backend Setup**
```bash
# Clone repository (when available)
git clone <repository-url>
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your database credentials
```

### **4. Initialize Database**
```bash
# Run schema creation
mysql -u root -p bookstore_db < db/schema.sql

# Or from Python:
python -c "
from db.connection import get_connection
conn = get_connection()
cursor = conn.cursor()
with open('db/schema.sql', 'r') as f:
    cursor.execute(f.read(), multi=True)
conn.commit()
print('Database initialized')
"
```

---

## **🔧 Backend Features**

### **✅ Complete Features**

#### **1. Database Layer**
- [x] Connection pooling and management
- [x] Transaction support
- [x] Parameterized queries (SQL injection protection)
- [x] Error handling with rollbacks

#### **2. Customer Services**
- [x] Registration and authentication
- [x] Book search (ISBN, title, author)
- [x] Shopping cart management
- [x] Checkout with transaction support
- [x] Order history

#### **3. Admin Services**
- [x] Add/Modify books
- [x] Manage publishers and authors
- [x] Confirm purchase orders
- [x] Monitor stock levels

#### **4. Business Logic**
- [x] Auto-reorder triggers (when stock < threshold)
- [x] Stock validation
- [x] Purchase order management
- [x] Sales reporting

#### **5. Analytics & Reports**
- [x] Monthly sales reports
- [x] Daily sales breakdown
- [x] Top 5 customers
- [x] Top 10 books
- [x] Purchase order statistics
- [x] Low stock alerts

### **🔄 Database Triggers**
1. **prevent_negative_stock** - Blocks stock updates that would result in negative inventory
2. **auto_generate_purchase_order** - Creates purchase orders when stock drops below threshold
3. **restock_on_confirmation** - Updates stock when purchase orders are confirmed

---

## **🚀 API Documentation (for Frontend)**

### **Authentication Endpoints**

#### **Register Customer**
```python
from services.customer_service import CustomerService

success, user_id, message = CustomerService.register_customer(
    username="john_doe",
    password="password123",
    fname="John",
    lname="Doe",
    email="john@example.com",
    phone="123-456-7890",
    address="123 Main St"
)
```

#### **Login**
```python
success, user_data, message = CustomerService.login(
    username="john_doe",
    password="password123"
)
# Returns: {'UserID': 1, 'Username': 'john_doe', 'Role': 'customer', ...}
```

### **Book Operations**

#### **Search Books**
```python
from services.shared_service import search_books

books = search_books("Python")
# Returns list of books with details including authors and publisher
```

#### **Get Book Details**
```python
book = get_book_details("978-0-13-484601-9")
```

### **Shopping Cart**

#### **Add to Cart**
```python
success, message = CustomerService.add_to_cart(
    customer_id=1,
    isbn="978-0-13-484601-9",
    quantity=2
)
```

#### **View Cart**
```python
cart_items = CustomerService.get_cart(customer_id=1)
```

#### **Checkout**
```python
success, order_id, message = CustomerService.checkout(
    customer_id=1,
    credit_card_number="4111111111111111",
    expiry_date="12/25",
    cvv="123"
)
```

### **Admin Operations**

#### **Add New Book**
```python
from services.admin_service import AdminService

success, message = AdminService.add_book(
    isbn="978-0-13-484601-9",
    title="Advanced Python Programming",
    publication_year=2023,
    price=59.99,
    category="Science",
    stock_quantity=50,
    threshold_quantity=10,
    publisher_id=1,
    author_ids=[1, 2]
)
```

#### **Manage Orders**
```python
# Get pending purchase orders
orders = AdminService.get_pending_purchase_orders()

# Confirm purchase order
success, message = AdminService.confirm_purchase_order(order_id=1)
```

### **Reports**

#### **Sales Reports**
```python
from queries.report_queries import ReportQueries

# Monthly sales
monthly = ReportQueries.monthly_sales(2024, 3)

# Daily sales
daily = ReportQueries.daily_sales("2024-03-15")

# Top customers
top_customers = ReportQueries.top_5_customers()

# Top books
top_books = ReportQueries.top_10_books()
```

---

## **🔐 Security Features**

1. **SQL Injection Protection**: All queries use parameterized inputs
2. **Transaction Safety**: ACID compliance for critical operations
3. **Input Validation**: Server-side validation for all inputs
4. **Error Handling**: Graceful degradation with meaningful error messages

---

## **🧪 Testing**

### **Run Example**
```bash
python main.py
```

### **Test Specific Features**
```python
# Test connection
python -c "from db.connection import get_connection; conn = get_connection(); print('✅ Connected' if conn else '❌ Failed')"

# Test search
python -c "from services.shared_service import search_books; results = search_books('Python'); print(f'Found {len(results)} books')"
```

---

## **📊 Database Schema Details**

### **Key Tables**
- **User**: Base user information
- **Book**: Core book data with stock management
- **Sales_Order**: Customer purchase records
- **Purchase_Order**: Inventory restocking orders
- **Cart**: Temporary cart storage

### **Relationships**
- One-to-Many: Publisher → Book
- Many-to-Many: Book ↔ Author (via BookAuthor)
- Inheritance: User ← Customer, User ← Admin

---

## **🚧 Pending Tasks for Frontend Team**

### **📱 Frontend Development**
```
frontend/
├── templates/          # HTML templates
├── static/            # CSS, JS, images
├── app.py             # Flask/FastAPI application
├── routes/            # Route definitions
└── forms/             # Form handling
```

### **Required Frontend Pages**
1. **Authentication Pages**
   - [ ] Login page
   - [ ] Registration page
   - [ ] User profile

2. **Customer Pages**
   - [ ] Homepage with book listings
   - [ ] Book search page
   - [ ] Book details page
   - [ ] Shopping cart page
   - [ ] Checkout page
   - [ ] Order history page

3. **Admin Pages**
   - [ ] Admin dashboard
   - [ ] Book management (Add/Edit)
   - [ ] Order management
   - [ ] Report viewing
   - [ ] Inventory management

### **API Integration Points**
- [ ] Connect frontend forms to backend services
- [ ] Implement session management
- [ ] Add client-side validation
- [ ] Create responsive UI components
- [ ] Implement error handling UI
- [ ] Add loading states and feedback

### **Optional Enhancements**
- [ ] User dashboard with recommendations
- [ ] Wishlist functionality
- [ ] Book ratings and reviews
- [ ] Advanced search filters
- [ ] Export reports to PDF/Excel
- [ ] Email notifications

---

## **🐛 Troubleshooting**

### **Common Issues**

1. **Connection Refused**
   ```bash
   # Check MySQL is running
   sudo systemctl status mysql
   
   # Verify credentials in .env file
   ```

2. **Module Not Found**
   ```bash
   # Ensure virtual environment is activated
   # Reinstall dependencies
   pip install -r requirements.txt --force-reinstall
   ```

3. **Database Errors**
   ```sql
   -- Check if tables exist
   USE bookstore_db;
   SHOW TABLES;
   
   -- Check triggers
   SHOW TRIGGERS;
   ```

### **Debug Mode**
```python
# Add to connection.py for detailed logging
import logging
logging.basicConfig(level=logging.DEBUG)
```

---

## **📈 Performance Considerations**

1. **Indexes**: All foreign keys are automatically indexed
2. **Query Optimization**: Reports use efficient GROUP BY and JOINs
3. **Connection Pooling**: Reuses database connections
4. **Transaction Scope**: Minimal lock duration for concurrent access

---

## **🤝 Integration Guidelines for Frontend**

### **Step 1: Understand the Data Flow**
```
Frontend Form → Backend Service → Database → Response → Frontend Display
```

### **Step 2: Error Handling Pattern**
```python
try:
    result = backend_function(params)
    if result[0]:  # success flag
        display_success(result[1])
    else:
        display_error(result[1])
except Exception as e:
    display_system_error(str(e))
```

### **Step 3: Session Management**
```python
# Store in session after login
session['user_id'] = user_data['UserID']
session['role'] = user_data['Role']

# Check in routes
if 'user_id' not in session:
    redirect_to_login()
```

### **Step 4: Data Formatting**
```python
# Backend returns raw data
{
    'ISBN': '978-0-13-484601-9',
    'Title': 'Advanced Python',
    'Price': 59.99
}

# Frontend formats for display
f"${book['Price']:.2f}"
f"ISBN: {book['ISBN']}"
```

---

## **🎓 Academic Requirements Covered**

### **Database Concepts**
- [x] ER Diagram implementation
- [x] Triggers and stored procedures
- [x] Transactions (ACID properties)
- [x] SQL queries (simple to complex)
- [x] Database constraints and validation

### **Software Engineering**
- [x] Layered architecture
- [x] Separation of concerns
- [x] Error handling
- [x] Code documentation
- [x] Security best practices

### **Project Management**
- [x] Modular design
- [x] Clear interfaces
- [x] Team collaboration ready
- [x] Comprehensive documentation