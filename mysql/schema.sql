CREATE DATABASE IF NOT EXISTS sales_reporting;
USE sales_reporting;

CREATE TABLE IF NOT EXISTS product_info (
  product_id INT PRIMARY KEY,
  product_name VARCHAR(255),
  category VARCHAR(100),
  cost_price DECIMAL(10,2)
);

CREATE TABLE IF NOT EXISTS store_details (
  store_id INT PRIMARY KEY,
  store_name VARCHAR(255),
  region VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS sales_raw (
  sale_id INT PRIMARY KEY,
  date DATE,
  product_id INT,
  store_id INT,
  quantity INT,
  unit_price DECIMAL(10,2),
  discount DECIMAL(10,2),
  inserted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS sales_cleaned (
  sale_id INT PRIMARY KEY,
  date DATE,
  product_id INT,
  store_id INT,
  quantity INT,
  unit_price DECIMAL(10,2),
  discount DECIMAL(10,2),
  revenue DECIMAL(12,2),
  cost DECIMAL(12,2),
  profit DECIMAL(12,2),
  region VARCHAR(100),
  product_name VARCHAR(255),
  category VARCHAR(100),
  inserted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

