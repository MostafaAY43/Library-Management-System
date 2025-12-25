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

##H1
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
    # 1. Connection & Validation
    conn = get_connection()
    if not conn:
        return False, "Database connection failed"
        
    cursor = conn.cursor()
    
    try:
        # 2. Start Transaction (CRITICAL: Because we update two tables)
        conn.start_transaction()
        
        # 3. Update the 'User' table (The "Parent" table)
        user_query = """
            UPDATE User 
            SET FName = %s, LName = %s, Email = %s, Phone = %s, Password = %s 
            WHERE UserID = %s
        """
        cursor.execute(user_query, (
            data['fname'], data['lname'], data['email'], 
            data['phone'], data['password'], user_id
        ))

        # 4. Update the 'Customer' table 
        # Only do this if the user role is 'customer'
        if role == 'customer':
            cust_query = "UPDATE Customer SET Address = %s WHERE UserID = %s"
            cursor.execute(cust_query, (data['address'], user_id))

        # 5. Commit all changes together
        conn.commit()
        return True, "Profile updated successfully"
            
    except Exception as e:
        # 6. Rollback: If Step 3 works but Step 4 fails, Step 3 is undone!
        conn.rollback()
        print(f"Error updating profile: {e}")
        return False, f"Update failed: {str(e)}"
        
    finally:
        # 7. Cleanup
        close_connection(conn, cursor)

