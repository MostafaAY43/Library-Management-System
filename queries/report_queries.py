from db.connection import get_connection, close_connection

class ReportQueries:
    
    @staticmethod
    def monthly_sales(year, month):
        """
        Get total sales for a specific month.
        
        Args:
            year, month
            
        Returns:
            Dictionary with sales summary
        """
        conn = get_connection()
        if not conn:
            return {"error": "Database connection failed"}
            
        cursor = conn.cursor(dictionary=True)
        
        try:
            query = """
            SELECT 
                DATE_FORMAT(so.Date, '%%Y-%%m') AS Month,
                COUNT(so.OrderID) AS TotalOrders,
                SUM(so.TotalAmount) AS TotalRevenue,
                SUM(soi.Quantity) AS TotalBooksSold
            FROM Sales_Order so
            JOIN Sales_Order_Item soi ON so.OrderID = soi.OrderID
            WHERE YEAR(so.Date) = %s AND MONTH(so.Date) = %s
            GROUP BY DATE_FORMAT(so.Date, '%%Y-%%m')
            """
            
            cursor.execute(query, (year, month))
            result = cursor.fetchone()
            
            return result or {
                "Month": f"{year}-{month:02d}",
                "TotalOrders": 0,
                "TotalRevenue": 0,
                "TotalBooksSold": 0
            }
            
        except Exception as e:
            print(f"Error getting monthly sales: {e}")
            return {"error": str(e)}
        finally:
            close_connection(conn, cursor)
    
    @staticmethod
    def daily_sales(date):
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
    def top_5_customers():
        """
        Get top 5 customers by total spending.
        
        Returns:
            List of top customers
        """
        conn = get_connection()
        if not conn:
            return []
            
        cursor = conn.cursor(dictionary=True)
        
        try:
            query = """
            SELECT 
                u.UserID,
                u.Username,
                u.FName,
                u.LName,
                u.Email,
                COUNT(so.OrderID) AS TotalOrders,
                SUM(so.TotalAmount) AS TotalSpent
            FROM User u
            JOIN Sales_Order so ON u.UserID = so.CustomerID
            GROUP BY u.UserID, u.Username, u.FName, u.LName, u.Email
            ORDER BY TotalSpent DESC
            LIMIT 5
            """
            
            cursor.execute(query)
            return cursor.fetchall()
            
        except Exception as e:
            print(f"Error getting top customers: {e}")
            return []
        finally:
            close_connection(conn, cursor)
    
    @staticmethod
    def top_10_books():
        """
        Get top 10 bestselling books.
        
        Returns:
            List of top books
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
                b.Category,
                p.Name AS Publisher,
                SUM(soi.Quantity) AS TotalSold,
                SUM(soi.Quantity * soi.Price) AS TotalRevenue
            FROM Book b
            JOIN Publisher p ON b.PublisherID = p.PublisherID
            JOIN Sales_Order_Item soi ON b.ISBN = soi.ISBN
            GROUP BY b.ISBN, b.Title, b.Category, p.Name
            ORDER BY TotalSold DESC
            LIMIT 10
            """
            
            cursor.execute(query)
            return cursor.fetchall()
            
        except Exception as e:
            print(f"Error getting top books: {e}")
            return []
        finally:
            close_connection(conn, cursor)
    
    @staticmethod
    def purchase_order_count():
        """
        Get count of purchase orders by status.
        
        Returns:
            Dictionary with counts
        """
        conn = get_connection()
        if not conn:
            return {}
            
        cursor = conn.cursor(dictionary=True)
        
        try:
            query = """
            SELECT 
                Status,
                COUNT(*) AS Count,
                SUM(Quantity) AS TotalBooksOrdered
            FROM Purchase_Order
            GROUP BY Status
            """
            
            cursor.execute(query)
            results = cursor.fetchall()
            
            # Format as dictionary
            status_counts = {row['Status']: row['Count'] for row in results}
            return status_counts
            
        except Exception as e:
            print(f"Error getting purchase order count: {e}")
            return {}
        finally:
            close_connection(conn, cursor)
    
    @staticmethod
    def get_low_stock_books():
        """
        Get books that are below threshold.
        
        Returns:
            List of low stock books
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
                b.StockQuantity,
                b.ThresholdQuantity,
                (b.ThresholdQuantity - b.StockQuantity) AS Needed,
                p.Name AS Publisher
            FROM Book b
            JOIN Publisher p ON b.PublisherID = p.PublisherID
            WHERE b.StockQuantity < b.ThresholdQuantity
            ORDER BY Needed DESC
            """
            
            cursor.execute(query)
            return cursor.fetchall()
            
        except Exception as e:
            print(f"Error getting low stock books: {e}")
            return []
        finally:
            close_connection(conn, cursor)