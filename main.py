from services.admin_service import AdminService
from services.customer_service import CustomerService
from services.shared_service import search_books, get_book_details
from queries.report_queries import ReportQueries

def main():
    """Example usage of all backend functions"""
    print("=== Bookstore Backend System ===\n")
    
    # Example: Customer registration
    print("1. Customer Registration Example:")
    success, user_id, message = CustomerService.register_customer(
        username="john_doe",
        password="password123",
        fname="John",
        lname="Doe",
        email="john@example.com",
        phone="123-456-7890",
        address="123 Main St"
    )
    print(f"Result: {message}")
    print(f"User ID: {user_id}\n")
    
    # Example: Search books
    print("2. Book Search Example:")
    books = search_books("Python")
    print(f"Found {len(books)} books matching 'Python'")
    for book in books[:3]:  # Show first 3
        print(f"  - {book['Title']} by {book['Authors']}")
    print()
    
    # Example: Add to cart
    if books:
        print("3. Add to Cart Example:")
        success, message = CustomerService.add_to_cart(
            customer_id=user_id,
            isbn=books[0]['ISBN'],
            quantity=2
        )
        print(f"Result: {message}\n")
    
    # Example: Admin add book
    print("4. Admin Add Book Example:")
    success, message = AdminService.add_book(
        isbn="978-0-13-484601-9",
        title="Advanced Python Programming",
        publication_year=2023,
        price=59.99,
        category="Science",
        stock_quantity=50,
        threshold_quantity=10,
        publisher_id=1,
        author_ids=[1, 2]  # Assuming author IDs exist
    )
    print(f"Result: {message}\n")
    
    # Example: Monthly report
    print("5. Monthly Sales Report Example:")
    monthly = ReportQueries.monthly_sales(2024, 3)
    print(f"March 2024 Sales: ${monthly.get('TotalRevenue', 0):.2f}")
    print(f"Books sold: {monthly.get('TotalBooksSold', 0)}")
    print()
    
    # Example: Top books report
    print("6. Top 10 Books Report Example:")
    top_books = ReportQueries.top_10_books()
    print(f"Top {len(top_books)} bestselling books:")
    for i, book in enumerate(top_books[:5], 1):  # Show top 5
        print(f"  {i}. {book['Title']} - Sold: {book['TotalSold']}")
    
    print("\n=== Backend ready for frontend integration ===")

if __name__ == "__main__":
    main()