-- 1. Create the Database
CREATE DATABASE IF NOT EXISTS FinanceDB;
USE FinanceDB;

-- 2. Create the Table
CREATE TABLE IF NOT EXISTS loan_applicants (
    id INT AUTO_INCREMENT PRIMARY KEY,
    income INT NOT NULL,
    loan_amount INT NOT NULL,
    credit_history INT NOT NULL, -- 1 for Good, 0 for Bad
    loan_status VARCHAR(1) NOT NULL -- 'Y' for Approved, 'N' for Rejected
);

-- 3. Insert Initial Training Data
-- We need a mix of data so the Machine Learning model can learn the patterns
INSERT INTO loan_applicants (income, loan_amount, credit_history, loan_status) VALUES 
(5000, 200, 1, 'Y'),
(2000, 150, 0, 'N'),
(6000, 300, 1, 'Y'),
(3000, 100, 1, 'Y'),
(1500, 50, 0, 'N'),
(8000, 500, 1, 'Y'),
(2500, 180, 0, 'N'),
(4000, 120, 1, 'Y'),
(9000, 600, 1, 'Y'),
(1200, 40, 0, 'N');