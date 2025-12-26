from db.connection import get_connection, close_connection

def search_books(search_term):
    """
    Search books by ISBN (exact) or title/author (partial).
    
    Args:
        search_term: String to search for
        
    Returns:
        List of book dictionaries or empty list if no results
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
            b.PublicationYear, 
            b.Price, 
            b.StockQuantity,
            b.ThresholdQuantity,
            b.Category,
            p.Name AS PublisherName,
            p.PublisherID,
            GROUP_CONCAT(a.Name SEPARATOR ', ') AS Authors
        FROM Book b
        JOIN Publisher p ON b.PublisherID = p.PublisherID
        LEFT JOIN BookAuthor ba ON b.ISBN = ba.ISBN
        LEFT JOIN Author a ON ba.AuthorID = a.AuthorID
        WHERE b.ISBN = %s 
           OR b.Title LIKE CONCAT('%%', %s, '%%')
           OR a.Name LIKE CONCAT('%%', %s, '%%')
        GROUP BY b.ISBN, b.Title, b.PublicationYear, b.Price, 
                 b.StockQuantity, b.ThresholdQuantity, b.Category,
                 p.Name, p.PublisherID
        ORDER BY b.Title
        """
        
        cursor.execute(query, (search_term, search_term, search_term))
        results = cursor.fetchall()
        
        return results
        
    except Exception as e:
        print(f"Error searching books: {e}")
        return []
    finally:
        close_connection(conn, cursor)

def get_book_details(isbn):
    """
    Get complete details for a specific book.
    
    Args:
        isbn: Book ISBN
        
    Returns:
        Dictionary with book details or None if not found
    """
    conn = get_connection()
    if not conn:
        return None
        
    cursor = conn.cursor(dictionary=True)
    
    try:
        query = """
        SELECT 
            b.*,
            p.Name AS PublisherName,
            GROUP_CONCAT(a.AuthorID) AS AuthorIDs,
            GROUP_CONCAT(a.Name SEPARATOR ', ') AS AuthorNames
        FROM Book b
        JOIN Publisher p ON b.PublisherID = p.PublisherID
        LEFT JOIN BookAuthor ba ON b.ISBN = ba.ISBN
        LEFT JOIN Author a ON ba.AuthorID = a.AuthorID
        WHERE b.ISBN = %s
        GROUP BY b.ISBN, b.Title, b.PublicationYear, b.Price, 
                 b.StockQuantity, b.ThresholdQuantity, b.Category,
                 b.PublisherID, p.Name
        """
        
        cursor.execute(query, (isbn,))
        result = cursor.fetchone()
        
        return result
        
    except Exception as e:
        print(f"Error getting book details: {e}")
        return None
    finally:
        close_connection(conn, cursor)

def get_all_categories():
    """
    Get all available book categories.
    
    Returns:
        List of category strings
    """
    return ['Science', 'Art', 'Religion', 'History', 'Geography']

def update_profile(user_id, role, data):
    """
    Updates profile and password for any user.
    If the user is a customer, it also updates their address.
    
    Args:
        user_id (int): The ID of the logged-in user.
        role (str): 'customer' or 'admin'.
        data (dict): {'fname', 'lname', 'email', 'phone', 'password', 'address'}
        
    Returns:
        tuple: (success: bool, message: str)
    """
    conn = get_connection()
    if not conn:
        return False, "Database connection failed"
        
    cursor = conn.cursor()
    
    try:
        #  Start Transaction since we are updating two tables so we update both at same instance 
        conn.start_transaction()
        
        #  Updating the 'User' table (
        user_query = """
            UPDATE User 
            SET FName = %s, LName = %s, Email = %s, Phone = %s, Password = %s 
            WHERE UserID = %s
        """
        cursor.execute(user_query, (
            data['fname'], data['lname'], data['email'], 
            data['phone'], data['password'], user_id
        ))

        #  Update the 'Customer' table address seperatley since the user only can do this 
        if role == 'customer':
            cust_query = "UPDATE Customer SET Address = %s WHERE UserID = %s"
            cursor.execute(cust_query, (data['address'], user_id))

        #  Commit all changes together (transacion comment)
        conn.commit()
        return True, "Profile updated successfully"
            
    except Exception as e:
        #  Rollback if error happens 
        conn.rollback()
        print(f"Error updating profile: {e}")
        return False, f"Update failed: {str(e)}"
        
    finally:
        # Cleanup
        close_connection(conn, cursor)


def search_books_filtered(search_term=None, category=None):
    """
    Searches for books with an optional category filter.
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
            b.StockQuantity,
            b.PublicationYear,
            p.Name AS PublisherName,
            GROUP_CONCAT(a.Name SEPARATOR ', ') AS Authors
        FROM Book b
        JOIN Publisher p ON b.PublisherID = p.PublisherID
        LEFT JOIN BookAuthor ba ON b.ISBN = ba.ISBN
        LEFT JOIN Author a ON ba.AuthorID = a.AuthorID
        WHERE 1=1
        """
        params = []

        if search_term:
            query += " AND (b.Title LIKE %s OR b.ISBN LIKE %s OR a.Name LIKE %s)"
            term = f"%{search_term}%"
            params.extend([term, term, term])

        if category and category != "All":
            query += " AND b.Category = %s"
            params.append(category)

        query += " GROUP BY b.ISBN ORDER BY b.Title"

        cursor.execute(query, tuple(params))
        return cursor.fetchall()

    except Exception as e:
        print(f"Error in filtered search: {e}")
        return []
    finally:
        close_connection(conn, cursor)


def search_books_by_publisher(publisher_name):
    """
    Fetches all books belonging to a specific publisher.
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
            b.StockQuantity,
            b.PublicationYear,
            p.Name AS PublisherName,
            GROUP_CONCAT(a.Name SEPARATOR ', ') AS Authors
        FROM Book b
        JOIN Publisher p ON b.PublisherID = p.PublisherID
        LEFT JOIN BookAuthor ba ON b.ISBN = ba.ISBN
        LEFT JOIN Author a ON ba.AuthorID = a.AuthorID
        WHERE p.Name LIKE %s
        GROUP BY b.ISBN
        ORDER BY b.Title
        """

        cursor.execute(query, (f"%{publisher_name}%",))
        return cursor.fetchall()

    except Exception as e:
        print(f"Error filtering by publisher: {e}")
        return []
    finally:
        close_connection(conn, cursor)


def verify_password(user_id, password):
    """
    Verify if the provided password matches the user's current password.

    Args:
        user_id (int): The user's ID
        password (str): The password to verify

    Returns:
        bool: True if password matches, False otherwise
    """
    conn = get_connection()
    if not conn:
        return False

    cursor = conn.cursor()

    try:
        query = "SELECT Password FROM User WHERE UserID = %s"
        cursor.execute(query, (user_id,))
        result = cursor.fetchone()

        if result and result[0] == password:
            return True
        return False

    except Exception as e:
        print(f"Error verifying password: {e}")
        return False
    finally:
        close_connection(conn, cursor)