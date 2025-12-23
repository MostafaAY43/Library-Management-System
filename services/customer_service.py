from db.connection import get_connection, close_connection

class CustomerService:
    
    @staticmethod
    def register_customer(username, password, fname, lname, email, phone, address):
        """
        Register a new customer.
        
        Args:
            username, password, fname, lname, email, phone, address
            
        Returns:
            Tuple (success: bool, message: str, user_id: int)
        """
        conn = get_connection()
        if not conn:
            return False, "Database connection failed", None
            
        cursor = conn.cursor()
        
        try:
            # Start transaction
            conn.start_transaction()
            
            # 1. Check if username already exists
            check_query = "SELECT UserID FROM User WHERE Username = %s"
            cursor.execute(check_query, (username,))
            if cursor.fetchone():
                return False, "Username already exists", None
            
            # 2. Insert into User table
            user_query = """
            INSERT INTO User (Username, Password, FName, LName, Email, Phone)
            VALUES (%s, %s, %s, %s, %s, %s)
            """
            cursor.execute(user_query, (username, password, fname, lname, email, phone))
            user_id = cursor.lastrowid
            
            # 3. Insert into Customer table
            customer_query = """
            INSERT INTO Customer (UserID, Address)
            VALUES (%s, %s)
            """
            cursor.execute(customer_query, (user_id, address))
            
            # Commit transaction
            conn.commit()
            
            return True, "Registration successful", user_id
            
        except Exception as e:
            conn.rollback()
            print(f"Error registering customer: {e}")
            return False, f"Registration failed: {str(e)}", None
        finally:
            close_connection(conn, cursor)
    
    @staticmethod
    def login(username, password):
        """
        Authenticate user.
        
        Args:
            username, password
            
        Returns:
            Tuple (success: bool, user_data: dict or None, message: str)
        """
        conn = get_connection()
        if not conn:
            return False, None, "Database connection failed"
            
        cursor = conn.cursor(dictionary=True)
        
        try:
            query = """
            SELECT u.UserID, u.Username, u.FName, u.LName, u.Email, u.Phone,
                   CASE 
                       WHEN c.UserID IS NOT NULL THEN 'customer'
                       WHEN a.UserID IS NOT NULL THEN 'admin'
                       ELSE 'unknown'
                   END AS Role,
                   c.Address
            FROM User u
            LEFT JOIN Customer c ON u.UserID = c.UserID
            LEFT JOIN Admin a ON u.UserID = a.UserID
            WHERE u.Username = %s AND u.Password = %s
            """
            
            cursor.execute(query, (username, password))
            user = cursor.fetchone()
            
            if user:
                return True, user, "Login successful"
            else:
                return False, None, "Invalid username or password"
                
        except Exception as e:
            print(f"Error during login: {e}")
            return False, None, f"Login error: {str(e)}"
        finally:
            close_connection(conn, cursor)
    
    @staticmethod
    def add_to_cart(customer_id, isbn, quantity):
        """
        Add book to shopping cart.
        
        Args:
            customer_id, isbn, quantity
            
        Returns:
            Tuple (success: bool, message: str)
        """
        conn = get_connection()
        if not conn:
            return False, "Database connection failed"
            
        cursor = conn.cursor()
        
        try:
            # Check if book exists and has enough stock
            stock_query = "SELECT StockQuantity FROM Book WHERE ISBN = %s"
            cursor.execute(stock_query, (isbn,))
            result = cursor.fetchone()
            
            if not result:
                return False, "Book not found"
            
            stock_quantity = result[0]
            if quantity > stock_quantity:
                return False, f"Not enough stock. Available: {stock_quantity}"
            
            # Check if item already in cart
            check_query = """
            SELECT Quantity FROM Cart 
            WHERE CustomerID = %s AND ISBN = %s
            """
            cursor.execute(check_query, (customer_id, isbn))
            existing = cursor.fetchone()
            
            if existing:
                # Update quantity
                new_quantity = existing[0] + quantity
                if new_quantity > stock_quantity:
                    return False, f"Not enough stock. Available: {stock_quantity}"
                
                update_query = """
                UPDATE Cart 
                SET Quantity = %s 
                WHERE CustomerID = %s AND ISBN = %s
                """
                cursor.execute(update_query, (new_quantity, customer_id, isbn))
            else:
                # Insert new cart item
                insert_query = """
                INSERT INTO Cart (CustomerID, ISBN, Quantity)
                VALUES (%s, %s, %s)
                """
                cursor.execute(insert_query, (customer_id, isbn, quantity))
            
            conn.commit()
            return True, "Item added to cart"
            
        except Exception as e:
            conn.rollback()
            print(f"Error adding to cart: {e}")
            return False, f"Failed to add to cart: {str(e)}"
        finally:
            close_connection(conn, cursor)
    
    @staticmethod
    def get_cart(customer_id):
        """
        Get customer's shopping cart with book details.
        
        Args:
            customer_id
            
        Returns:
            List of cart items with book details
        """
        conn = get_connection()
        if not conn:
            return []
            
        cursor = conn.cursor(dictionary=True)
        
        try:
            query = """
            SELECT 
                c.ISBN,
                c.Quantity,
                b.Title,
                b.Price,
                b.StockQuantity,
                (b.Price * c.Quantity) AS Subtotal
            FROM Cart c
            JOIN Book b ON c.ISBN = b.ISBN
            WHERE c.CustomerID = %s
            """
            
            cursor.execute(query, (customer_id,))
            return cursor.fetchall()
            
        except Exception as e:
            print(f"Error getting cart: {e}")
            return []
        finally:
            close_connection(conn, cursor)
    
    @staticmethod
    def checkout(customer_id, credit_card_number, expiry_date, cvv):
        """
        Process customer checkout (MAJOR TRANSACTION).
        
        Args:
            customer_id, credit_card_number, expiry_date, cvv
            
        Returns:
            Tuple (success: bool, order_id: int or None, message: str)
        """
        conn = get_connection()
        if not conn:
            return False, None, "Database connection failed"
            
        cursor = conn.cursor()
        
        try:
            # Start transaction
            conn.start_transaction()
            
            # 1. Get cart items
            cart_query = """
            SELECT ISBN, Quantity FROM Cart WHERE CustomerID = %s
            """
            cursor.execute(cart_query, (customer_id,))
            cart_items = cursor.fetchall()
            
            if not cart_items:
                return False, None, "Cart is empty"
            
            # 2. Validate stock and calculate total
            total_amount = 0
            order_items = []
            
            for isbn, quantity in cart_items:
                # Check stock with FOR UPDATE to lock rows
                stock_query = """
                SELECT Price, StockQuantity FROM Book 
                WHERE ISBN = %s FOR UPDATE
                """
                cursor.execute(stock_query, (isbn,))
                book = cursor.fetchone()
                
                if not book:
                    conn.rollback()
                    return False, None, f"Book {isbn} not found"
                
                price, stock = book
                if quantity > stock:
                    conn.rollback()
                    return False, None, f"Not enough stock for {isbn}"
                
                total_amount += price * quantity
                order_items.append((isbn, quantity, price))
            
            # 3. Simple credit card validation (for demo)
            if not (len(credit_card_number) == 16 and credit_card_number.isdigit()):
                conn.rollback()
                return False, None, "Invalid credit card number"
            
            # 4. Create sales order
            order_query = """
            INSERT INTO Sales_Order (CustomerID, Date, TotalAmount)
            VALUES (%s, CURDATE(), %s)
            """
            cursor.execute(order_query, (customer_id, total_amount))
            order_id = cursor.lastrowid
            
            # 5. Create order items and update stock
            for isbn, quantity, price in order_items:
                # Insert order item
                item_query = """
                INSERT INTO Sales_Order_Item (OrderID, ISBN, Quantity, Price)
                VALUES (%s, %s, %s, %s)
                """
                cursor.execute(item_query, (order_id, isbn, quantity, price))
                
                # Update book stock
                update_query = """
                UPDATE Book 
                SET StockQuantity = StockQuantity - %s 
                WHERE ISBN = %s
                """
                cursor.execute(update_query, (quantity, isbn))
            
            # 6. Clear cart
            clear_query = "DELETE FROM Cart WHERE CustomerID = %s"
            cursor.execute(clear_query, (customer_id,))
            
            # Commit transaction
            conn.commit()
            return True, order_id, "Checkout successful"
            
        except Exception as e:
            conn.rollback()
            print(f"Error during checkout: {e}")
            return False, None, f"Checkout failed: {str(e)}"
        finally:
            close_connection(conn, cursor)