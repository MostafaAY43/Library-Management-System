USE bookstore;
-- prevent_negative_stock trigger
DELIMITER $$

CREATE TRIGGER prevent_negative_stock
BEFORE UPDATE ON Book
FOR EACH ROW
BEGIN
    IF NEW.StockQuantity < 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Stock quantity cannot be negative';
    END IF;
END$$

DELIMITER ;

-- auto_reorder trigger
DELIMITER $$

CREATE TRIGGER auto_reorder
AFTER UPDATE ON Book
FOR EACH ROW
BEGIN
    IF OLD.StockQuantity > OLD.ThresholdQuantity
       AND NEW.StockQuantity < NEW.ThresholdQuantity THEN

        INSERT INTO Purchase_Order
        (ISBN, PublisherID, Quantity, Date, Status)
        VALUES
        (NEW.ISBN, NEW.PublisherID, (NEW.ThresholdQuantity - NEW.StockQuantity) + 50, CURDATE(), 'Pending');

    END IF;
END$$

DELIMITER ;

-- confirm_restock trigger
DELIMITER $$

CREATE TRIGGER confirm_restock
AFTER UPDATE ON Purchase_Order
FOR EACH ROW
BEGIN
    IF OLD.Status = 'Pending' AND NEW.Status = 'Confirmed' THEN
        UPDATE Book
        SET StockQuantity = StockQuantity + NEW.Quantity
        WHERE ISBN = NEW.ISBN;
    END IF;
END$$

DELIMITER ;
