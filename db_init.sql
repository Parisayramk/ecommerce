-- Create database and products table
CREATE DATABASE IF NOT EXISTS midlevel_ecommerce CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE midlevel_ecommerce;

CREATE TABLE IF NOT EXISTS products (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(255) NOT NULL,
  description TEXT,
  price DECIMAL(10,2) NOT NULL DEFAULT 0.00,
  quantity INT NOT NULL DEFAULT 0,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
