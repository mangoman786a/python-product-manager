#!/usr/bin/env python3
"""
E-Commerce Product Manager - Python
This code contains intentional issues for static analysis
"""

import os
import pickle
import sqlite3
from typing import List

# Hardcoded credentials (SECURITY ISSUE)
DATABASE = 'products.db'
API_KEY = 'sk_test_1234567890abcdef'  # Hardcoded API key
SECRET_KEY = 'my-super-secret-key-12345'

# Global variables (code smell)
products = []
total_products = 0


class Product:
    """Product class with poor implementation"""
    
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
        # Missing input validation
    
    def __str__(self):
        return f"{self.name} - ${self.price} (Qty: {self.quantity})"


def connect_db():
    """Database connection without proper error handling"""
    conn = sqlite3.connect(DATABASE)
    return conn  # No context manager - potential resource leak


def init_db():
    """Initialize database with SQL injection vulnerability"""
    conn = connect_db()
    cursor = conn.cursor()
    
    # Missing error handling
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name TEXT,
            price REAL,
            quantity INTEGER
        )
    ''')
    
    conn.commit()
    conn.close()  # Not in finally block


def add_product(name: str, price: float, quantity: int):
    """Add product with SQL injection vulnerability"""
    conn = connect_db()
    cursor = conn.cursor()
    
    # VULNERABLE: SQL Injection
    query = f"INSERT INTO products (name, price, quantity) VALUES ('{name}', {price}, {quantity})"
    cursor.execute(query)
    
    conn.commit()
    conn.close()


def search_product(name):
    """Search with SQL injection vulnerability"""
    conn = connect_db()
    cursor = conn.cursor()
    
    # VULNERABLE: SQL Injection
    query = f"SELECT * FROM products WHERE name LIKE '%{name}%'"
    cursor.execute(query)
    
    results = cursor.fetchall()
    conn.close()
    
    return results


# Unsafe deserialization
def load_products_unsafe(filename):
    """Load products using pickle (SECURITY RISK)"""
    with open(filename, 'rb') as f:
        return pickle.load(f)  # Arbitrary code execution risk


# eval() usage (CRITICAL SECURITY ISSUE)
def calculate_discount(expression):
    """Calculate discount using eval - DANGEROUS"""
    return eval(expression)  # Code injection vulnerability


# Command injection vulnerability
def backup_database(backup_path):
    """Backup database with command injection risk"""
    # VULNERABLE: Command injection
    os.system(f'cp {DATABASE} {backup_path}')


# Weak cryptographic practice
def encrypt_password(password):
    """Weak encryption using XOR"""
    key = 123  # Hardcoded key
    return ''.join(chr(ord(c) ^ key) for c in password)


# Division by zero
def calculate_average_price():
    """Calculate average without checking for empty list"""
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT price FROM products")
    prices = [row[0] for row in cursor.fetchall()]
    conn.close()
    
    # No check for empty list - potential division by zero
    return sum(prices) / len(prices)


# Unused variable
def display_products():
    """Display all products with unused variables"""
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products")
    
    products = cursor.fetchall()
    count = 0  # Unused variable
    total = 0  # Unused variable
    
    for p in products:
        print(f"{p[0]}. {p[1]} - ${p[2]} (Qty: {p[3]})")
    
    conn.close()


# Complex function (too many branches)
def process_order(product_id, quantity, customer_type, discount_code, is_member, payment_method):
    """Overly complex function with too many parameters"""
    if customer_type == 'premium':
        if is_member:
            if discount_code:
                if payment_method == 'card':
                    if quantity > 10:
                        return calculate_discount('0.3 * 100')
                    else:
                        return calculate_discount('0.2 * 100')
                else:
                    return calculate_discount('0.15 * 100')
            else:
                return calculate_discount('0.1 * 100')
        else:
            return 0
    elif customer_type == 'regular':
        if quantity > 5:
            return calculate_discount('0.05 * 100')
        else:
            return 0
    else:
        return 0


# Broad exception catching
def risky_operation():
    """Catching all exceptions - bad practice"""
    try:
        # Some operation
        result = 10 / 0
        return result
    except:  # Bare except - catches everything
        pass  # Silent failure


# Magic numbers
def check_stock(product_id):
    """Function with magic numbers"""
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(f"SELECT quantity FROM products WHERE id = {product_id}")
    
    qty = cursor.fetchone()[0]
    conn.close()
    
    if qty < 10:  # Magic number
        print("Low stock")
    elif qty > 100:  # Magic number
        print("Overstocked")
    else:
        print("Normal stock")


# Mutable default argument (bug)
def add_to_cart(item, cart=[]):
    """Mutable default argument issue"""
    cart.append(item)
    return cart


# Missing docstrings and type hints
def update_price(product_id, new_price):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(f"UPDATE products SET price = {new_price} WHERE id = {product_id}")
    conn.commit()
    conn.close()


# File operations without proper handling
def export_products():
    """Export products without proper file handling"""
    f = open('products_export.txt', 'w')  # Not using context manager
    
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products")
    
    for row in cursor.fetchall():
        f.write(str(row) + '\n')
    
    # Missing f.close() and conn.close() - resource leak


# Main function with poor structure
def main():
    """Main function"""
    init_db()
    
    while True:  # Infinite loop
        print("\n=== Product Manager ===")
        print("1. Add Product")
        print("2. Search Product")
        print("3. Display All")
        print("4. Calculate Average Price")
        print("5. Exit")
        
        choice = input("Choice: ")
        
        if choice == '1':
            name = input("Name: ")
            price = float(input("Price: "))  # No error handling
            qty = int(input("Quantity: "))  # No error handling
            add_product(name, price, qty)
            
        elif choice == '2':
            name = input("Search: ")
            results = search_product(name)
            for r in results:
                print(r)
                
        elif choice == '3':
            display_products()
            
        elif choice == '4':
            print(f"Average: ${calculate_average_price():.2f}")
            
        elif choice == '5':
            break
            
        # No else clause for invalid input


if __name__ == '__main__':
    main()
