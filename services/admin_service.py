from db.connection import get_connection, close_connection

class AdminService:
    
    @staticmethod
    def add_book(isbn, title, publication_year, price, category, 
                 stock_quantity, threshold_quantity, publisher_id, author_ids):
        """
        Add a new book to the system.
        
        Args:
            Book details and list of author_ids
            
        Returns:
            Tuple (success: bool, message: str)
        """
        conn = get_connection()
        if not conn:
            return False, "Database connection failed"
            
        cursor = conn.cursor()
        
        try:
            conn.start_transaction()
            
            # 1. Check if book already exists
            check_query = "SELECT ISBN FROM Book WHERE ISBN = %s"
            cursor.execute(check_query, (isbn,))
            if cursor.fetchone():
                return False, "Book with this ISBN already exists"
            
            # 2. Validate publisher exists
            publisher_query = "SELECT PublisherID FROM Publisher WHERE PublisherID = %s"
            cursor.execute(publisher_query, (publisher_id,))
            if not cursor.fetchone():
                return False, "Publisher not found"
            
            # 3. Validate category
            valid_categories = ['Science', 'Art', 'Religion', 'History', 'Geography']
            if category not in valid_categories:
                return False, f"Invalid category. Must be one of: {', '.join(valid_categories)}"
            
            # 4. Insert book
            book_query = """
            INSERT INTO Book (ISBN, Title, PublicationYear, Price, Category, 
                             StockQuantity, ThresholdQuantity, PublisherID)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(book_query, (isbn, title, publication_year, price, 
                                       category, stock_quantity, threshold_quantity, 
                                       publisher_id))
            
            # 5. Add authors
            for author_id in author_ids:
                # Check if author exists
                author_query = "SELECT AuthorID FROM Author WHERE AuthorID = %s"
                cursor.execute(author_query, (author_id,))
                if not cursor.fetchone():
                    return False, f"Author ID {author_id} not found"
                
                # Add book-author relationship
                book_author_query = """
                INSERT INTO BookAuthor (ISBN, AuthorID)
                VALUES (%s, %s)
                """
                cursor.execute(book_author_query, (isbn, author_id))
            
            conn.commit()
            return True, "Book added successfully"
            
        except Exception as e:
            conn.rollback()
            print(f"Error adding book: {e}")
            return False, f"Failed to add book: {str(e)}"
        finally:
            close_connection(conn, cursor)
    
    @staticmethod
    def modify_book(isbn, updates):
        """
        Modify book details.
        
        Args:
            isbn: Book ISBN
            updates: Dictionary of fields to update
            
        Returns:
            Tuple (success: bool, message: str)
        """
        if not updates:
            return False, "No updates provided"
        
        conn = get_connection()
        if not conn:
            return False, "Database connection failed"
            
        cursor = conn.cursor()
        
        try:
            # Build dynamic update query
            set_clause = []
            values = []
            
            allowed_fields = ['Title', 'PublicationYear', 'Price', 'Category', 
                             'StockQuantity', 'ThresholdQuantity', 'PublisherID']
            
            for field, value in updates.items():
                if field in allowed_fields:
                    set_clause.append(f"{field} = %s")
                    values.append(value)
            
            if not set_clause:
                return False, "No valid fields to update"
            
            values.append(isbn)  # For WHERE clause
            
            query = f"UPDATE Book SET {', '.join(set_clause)} WHERE ISBN = %s"
            
            cursor.execute(query, values)
            conn.commit()
            
            if cursor.rowcount > 0:
                return True, "Book updated successfully"
            else:
                return False, "Book not found or no changes made"
                
        except Exception as e:
            conn.rollback()
            print(f"Error modifying book: {e}")
            return False, f"Failed to modify book: {str(e)}"
        finally:
            close_connection(conn, cursor)
    
    @staticmethod
    def confirm_purchase_order(purchase_order_id):
        """
        Confirm a pending purchase order.
        
        Args:
            purchase_order_id
            
        Returns:
            Tuple (success: bool, message: str)
        """
        conn = get_connection()
        if not conn:
            return False, "Database connection failed"
            
        cursor = conn.cursor()
        
        try:
            conn.start_transaction()
            
            # 1. Check if order exists and is pending
            check_query = """
            SELECT Status FROM Purchase_Order 
            WHERE PurchaseOrderID = %s FOR UPDATE
            """
            cursor.execute(check_query, (purchase_order_id,))
            result = cursor.fetchone()
            
            if not result:
                return False, "Purchase order not found"
            
            if result[0] != 'Pending':
                return False, "Purchase order is not pending"
            
            # 2. Update status to Confirmed
            update_query = """
            UPDATE Purchase_Order 
            SET Status = 'Confirmed' 
            WHERE PurchaseOrderID = %s
            """
            cursor.execute(update_query, (purchase_order_id,))
            
            # 3. Trigger will handle stock update automatically
            
            conn.commit()
            return True, "Purchase order confirmed successfully"
            
        except Exception as e:
            conn.rollback()
            print(f"Error confirming purchase order: {e}")
            return False, f"Failed to confirm: {str(e)}"
        finally:
            close_connection(conn, cursor)
    
    @staticmethod
    def get_pending_purchase_orders():
        """
        Get all pending purchase orders.
        
        Returns:
            List of purchase orders with details
        """
        conn = get_connection()
        if not conn:
            return []
            
        cursor = conn.cursor(dictionary=True)
        
        try:
            query = """
            SELECT 
                po.PurchaseOrderID,
                po.ISBN,
                b.Title,
                po.Quantity,
                po.Date,
                p.Name AS PublisherName,
                po.AdminID,
                u.Username AS AdminUsername
            FROM Purchase_Order po
            JOIN Book b ON po.ISBN = b.ISBN
            JOIN Publisher p ON po.PublisherID = p.PublisherID
            LEFT JOIN User u ON po.AdminID = u.UserID
            WHERE po.Status = 'Pending'
            ORDER BY po.Date
            """
            
            cursor.execute(query)
            return cursor.fetchall()
            
        except Exception as e:
            print(f"Error getting purchase orders: {e}")
            return []
        finally:
            close_connection(conn, cursor)
    
    @staticmethod
    def add_publisher(name, address, phone_number):
        """
        Add a new publisher.
        
        Args:
            name, address, phone_number
            
        Returns:
            Tuple (success: bool, publisher_id: int or None, message: str)
        """
        conn = get_connection()
        if not conn:
            return False, None, "Database connection failed"
            
        cursor = conn.cursor()
        
        try:
            query = """
            INSERT INTO Publisher (Name, Address, PhoneNumber)
            VALUES (%s, %s, %s)
            """
            cursor.execute(query, (name, address, phone_number))
            conn.commit()
            
            publisher_id = cursor.lastrowid
            return True, publisher_id, "Publisher added successfully"
            
        except Exception as e:
            conn.rollback()
            print(f"Error adding publisher: {e}")
            return False, None, f"Failed to add publisher: {str(e)}"
        finally:
            close_connection(conn, cursor)
    
    @staticmethod
    def add_author(name):
        """
        Add a new author.
        
        Args:
            name
            
        Returns:
            Tuple (success: bool, author_id: int or None, message: str)
        """
        conn = get_connection()
        if not conn:
            return False, None, "Database connection failed"
            
        cursor = conn.cursor()
        
        try:
            query = "INSERT INTO Author (Name) VALUES (%s)"
            cursor.execute(query, (name,))
            conn.commit()
            
            author_id = cursor.lastrowid
            return True, author_id, "Author added successfully"
            
        except Exception as e:
            conn.rollback()
            print(f"Error adding author: {e}")
            return False, None, f"Failed to add author: {str(e)}"
        finally:
            close_connection(conn, cursor)