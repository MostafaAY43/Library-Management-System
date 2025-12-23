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