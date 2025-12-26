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

    @staticmethod
    def get_daily_sales(date):
        """
        Get sales for a specific day.

        Args:
            date (string in 'YYYY-MM-DD' format)

        Returns:
            List of orders for that day
        """
        conn = get_connection()
        if not conn:
            return []

        cursor = conn.cursor(dictionary=True)

        try:
            query = """
                SELECT 
                    so.OrderID,
                    so.CustomerID,
                    u.Username,
                    u.FName,
                    u.LName,
                    so.TotalAmount,
                    so.Date,
                    COUNT(soi.ISBN) AS ItemsCount
                FROM Sales_Order so
                JOIN User u ON so.CustomerID = u.UserID
                JOIN Sales_Order_Item soi ON so.OrderID = soi.OrderID
                WHERE so.Date = %s
                GROUP BY so.OrderID, so.CustomerID, u.Username, 
                         u.FName, u.LName, so.TotalAmount, so.Date
                ORDER BY so.OrderID
                """

            cursor.execute(query, (date,))
            return cursor.fetchall()

        except Exception as e:
            print(f"Error getting daily sales: {e}")
            return []
        finally:
            close_connection(conn, cursor)
    @staticmethod
    def get_previous_month_sales():
        """
        Calculates the total sales and number of orders for the previous calendar month.

        Returns:
            dict: {'total_revenue': 1250.50, 'order_count': 45}
        """
        conn = get_connection()
        if not conn:
            return {'total_revenue': 0, 'order_count': 0}

        cursor = conn.cursor(dictionary=True)

        try:
            # 1. 'LAST_DAY(CURRENT_DATE - INTERVAL 1 MONTH)' gets the end of last month.
            # 2. 'DATE_FORMAT(..., "%Y-%m-01")' gets the start of last month.
            query = """
            SELECT 
                SUM(TotalAmount) AS total_revenue, 
                COUNT(OrderID) AS order_count
            FROM Sales_Order
            WHERE Date >= DATE_FORMAT(CURRENT_DATE - INTERVAL 1 MONTH, '%Y-%m-01')
              AND Date <= LAST_DAY(CURRENT_DATE)
            """

            cursor.execute(query)
            result = cursor.fetchone()

            # If there were no sales, SUM returns NULL. convert that to 0.
            if result['total_revenue'] is None:
                result['total_revenue'] = 0.0

            return result

        except Exception as e:
            print(f"Error calculating monthly sales: {e}")
            return {'total_revenue': 0, 'order_count': 0}

        finally:
            close_connection(conn, cursor)

    @staticmethod
    def get_top_customers_last_3_months():
        """
        Identifies the top 5 customers who spent the most money in the last 3 months.

        Returns:
            list: A list of dictionaries containing Customer Name and Total Spent.
        """
        conn = get_connection()
        if not conn:
            return []

        cursor = conn.cursor(dictionary=True)

        try:
            # We join User and Sales_Order
            # We filter for dates greater than 3 months ago
            query = """
            SELECT 
                u.FName, 
                u.LName, 
                u.Email,
                SUM(so.TotalAmount) AS total_spent,
                COUNT(so.OrderID) AS number_of_orders
            FROM User u
            JOIN Sales_Order so ON u.UserID = so.CustomerID
            WHERE so.Date >= CURRENT_DATE - INTERVAL 3 MONTH
            GROUP BY u.UserID
            ORDER BY total_spent DESC
            LIMIT 5
            """

            cursor.execute(query)
            results = cursor.fetchall()

            return results

        except Exception as e:
            print(f"Error fetching top customers: {e}")
            return []

        finally:
            close_connection(conn, cursor)

    @staticmethod
    def get_top_10_books_3_months():
        """
        Identifies the 10 most popular books based on quantity sold in the last 3 months.

        Returns:
            list: A list of dictionaries with Title, Author, and Total Sold.
        """
        conn = get_connection()
        if not conn:
            return []

        cursor = conn.cursor(dictionary=True)

        try:
            # join Sales_Order_Item (to get quantities)
            # with Sales_Order (to filter by date)
            # and Book (to get the Title)
            query = """
            SELECT 
                b.Title, 
                b.ISBN,
                SUM(soi.Quantity) AS total_sold
            FROM Sales_Order_Item soi
            JOIN Sales_Order so ON soi.OrderID = so.OrderID
            JOIN Book b ON soi.ISBN = b.ISBN
            WHERE so.Date >= CURRENT_DATE - INTERVAL 3 MONTH
            GROUP BY b.ISBN, b.Title
            ORDER BY total_sold DESC
            LIMIT 10
            """

            cursor.execute(query)
            results = cursor.fetchall()

            return results

        except Exception as e:
            print(f"Error fetching top books: {e}")
            return []

        finally:
            # 2. Cleanup
            close_connection(conn, cursor)

    @staticmethod
    def get_book_order_counts():
        """
        Retrieves a list of all books and the total number of purchase orders
        placed to publishers for each book.

        Returns:
            list: A list of dictionaries with Title, ISBN, and times_ordered.
        """
        conn = get_connection()
        if not conn:
            return []

        cursor = conn.cursor(dictionary=True)

        try:
            query = """
            SELECT 
                b.Title, 
                b.ISBN,
                b.Category,
                b.StockQuantity,
                p.Name AS PublisherName,
                COUNT(po.PurchaseOrderID) AS times_ordered,
                COALESCE(SUM(po.Quantity), 0) AS total_quantity_ordered
            FROM Book b
            JOIN Publisher p ON b.PublisherID = p.PublisherID
            LEFT JOIN Purchase_Order po ON b.ISBN = po.ISBN
            GROUP BY b.ISBN, b.Title, b.Category, b.StockQuantity, p.Name
            ORDER BY times_ordered DESC
            """

            cursor.execute(query)
            return cursor.fetchall()

        except Exception as e:
            print(f"Error fetching book order counts: {e}")
            return []

        finally:
            close_connection(conn, cursor)

    @staticmethod
    def get_low_stock_books():
        """
        Get books that are below threshold with full details.

        Returns:
            List of low stock books with all details
        """
        conn = get_connection()
        if not conn:
            return []

        cursor = conn.cursor(dictionary=True)

        try:
            query = """
            SELECT 
                b.ISBN,
                b.Title,
                b.Price,
                b.Category,
                b.PublicationYear,
                b.StockQuantity,
                b.ThresholdQuantity,
                (b.ThresholdQuantity - b.StockQuantity) AS Needed,
                p.Name AS PublisherName,
                p.PublisherID,
                GROUP_CONCAT(a.Name SEPARATOR ', ') AS Authors
            FROM Book b
            JOIN Publisher p ON b.PublisherID = p.PublisherID
            LEFT JOIN BookAuthor ba ON b.ISBN = ba.ISBN
            LEFT JOIN Author a ON ba.AuthorID = a.AuthorID
            WHERE b.StockQuantity < b.ThresholdQuantity
            GROUP BY b.ISBN, b.Title, b.Price, b.Category, b.PublicationYear,
                     b.StockQuantity, b.ThresholdQuantity, p.Name, p.PublisherID
            ORDER BY Needed DESC
            """

            cursor.execute(query)
            return cursor.fetchall()

        except Exception as e:
            print(f"Error getting low stock books: {e}")
            return []
        finally:
            close_connection(conn, cursor)