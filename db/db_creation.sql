-- Database Creation Script
CREATE DATABASE IF NOT EXISTS bookstore;
USE bookstore;

-- user table
CREATE TABLE User (
    UserID INT AUTO_INCREMENT PRIMARY KEY,
    Username VARCHAR(50) UNIQUE NOT NULL,
    Password VARCHAR(255) NOT NULL,
    FName VARCHAR(50),
    LName VARCHAR(50),
    Email VARCHAR(100),
    Phone VARCHAR(20)
);

-- Customer table
CREATE TABLE Customer (
    UserID INT PRIMARY KEY,
    Address VARCHAR(255),
    FOREIGN KEY (UserID) REFERENCES User(UserID)
        ON DELETE CASCADE
);

-- Admin table
CREATE TABLE Admin (
    UserID INT PRIMARY KEY,
    FOREIGN KEY (UserID) REFERENCES User(UserID)
        ON DELETE CASCADE
);

-- Publisher table
CREATE TABLE Publisher (
    PublisherID INT AUTO_INCREMENT PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Address VARCHAR(255),
    PhoneNumber VARCHAR(20)
);

-- Author table
CREATE TABLE Author (
    AuthorID INT AUTO_INCREMENT PRIMARY KEY,
    Name VARCHAR(100) NOT NULL
);

-- Book table 
CREATE TABLE Book (
    ISBN VARCHAR(20) PRIMARY KEY,
    Title VARCHAR(200) NOT NULL,
    PublicationYear INT,
    Price DECIMAL(10,2) NOT NULL,
    Category ENUM('Science','Art','Religion','History','Geography') NOT NULL,
    StockQuantity INT NOT NULL,
    ThresholdQuantity INT NOT NULL,
    PublisherID INT,
    FOREIGN KEY (PublisherID) REFERENCES Publisher(PublisherID)
);

-- BookAuthor table 
CREATE TABLE BookAuthor (
    ISBN VARCHAR(20),
    AuthorID INT,
    PRIMARY KEY (ISBN, AuthorID),
    FOREIGN KEY (ISBN) REFERENCES Book(ISBN) ON DELETE CASCADE,
    FOREIGN KEY (AuthorID) REFERENCES Author(AuthorID) ON DELETE CASCADE
);

-- Purchase_Order table
CREATE TABLE Purchase_Order (
    PurchaseOrderID INT AUTO_INCREMENT PRIMARY KEY,
    ISBN VARCHAR(20),
    PublisherID INT,
    Quantity INT NOT NULL,
    Date DATE,
    Status ENUM('Pending','Confirmed') DEFAULT 'Pending',
    AdminID INT,
    FOREIGN KEY (ISBN) REFERENCES Book(ISBN),
    FOREIGN KEY (PublisherID) REFERENCES Publisher(PublisherID),
    FOREIGN KEY (AdminID) REFERENCES Admin(UserID)
);


-- Sales_Order table
CREATE TABLE Sales_Order (
    OrderID INT AUTO_INCREMENT PRIMARY KEY,
    CustomerID INT,
    Date DATE,
    TotalAmount DECIMAL(10,2),
    FOREIGN KEY (CustomerID) REFERENCES Customer(UserID)
);

-- Sales_Order_Item table
CREATE TABLE Sales_Order_Item (
    OrderID INT,
    ISBN VARCHAR(20),
    Quantity INT NOT NULL,
    Price DECIMAL(10,2),
    PRIMARY KEY (OrderID, ISBN),
    FOREIGN KEY (OrderID) REFERENCES Sales_Order(OrderID) ON DELETE CASCADE,
    FOREIGN KEY (ISBN) REFERENCES Book(ISBN)
);

-- Cart Table
CREATE TABLE Cart (
    CustomerID INT,
    ISBN VARCHAR(20),
    Quantity INT NOT NULL,
    PRIMARY KEY (CustomerID, ISBN),
    FOREIGN KEY (CustomerID) REFERENCES Customer(UserID) ON DELETE CASCADE,
    FOREIGN KEY (ISBN) REFERENCES Book(ISBN)
);


