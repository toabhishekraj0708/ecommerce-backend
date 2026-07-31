
import sqlite3
from model.product import Product
class ProductRepository:
    def __init__(self, db:sqlite3.Connection):
        self.db = db


    def create_product(self, product_data):
        cursor = self.db.cursor()
        cursor.execute("""
            INSERT INTO product
            ( category, sub_category, type, brand, specification, id, price)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (

                product_data.category,
                product_data.sub_category,
                product_data.type,
                product_data.brand,
                product_data.specification,
                product_data.id,
                product_data.price
            )
        )
        self.db.commit()

    def update_product(self, product_id, product_data):
        cursor = self.db.cursor()
        cursor.execute("""
            UPDATE product
            SET category = ?, sub_category = ?, type = ?, brand = ?, specification = ?, id = ?, price = ?
            WHERE id = ?
            """,
            (
        
                product_data.category,
                product_data.sub_category,
                product_data.type,
                product_data.brand,
                product_data.specification,
                product_data.id,
                product_data.price,
                product_id
            )
        )
        self.db.commit()

    def delete_product(self, product_id):
        cursor = self.db.cursor()
        cursor.execute(
            "DELETE FROM product WHERE id = ?",
            (product_id,)
        )
        self.db.commit()
        return cursor.rowcount

    def get_product_by_id(self, product_id):
        cursor = self.db.cursor()
        cursor.execute("""
            SELECT category, sub_category, type, brand, specification, id, price
            FROM product WHERE id = ?
        """, (product_id,))
        row = cursor.fetchone()
        if row:
            return Product(row[0], row[1], row[2], row[3], row[4], row[5], row[6])
        else:
            return None
        

    def get_all_products(self):
        cursor = self.db.cursor()
        cursor.execute("""
            SELECT category, sub_category, type, brand, specification, id, price
            FROM product
        """)
        rows = cursor.fetchall()
        products = []
        for row in rows:
            products.append(Product(row[0], row[1], row[2], row[3], row[4], row[5], row[6]))

        return products
    
    def display_products_by_price(self, product_price):
        cursor = self.db.cursor()
        cursor.execute("""
            SELECT category, sub_category, type, brand, specification, id, price
            FROM product WHERE price = ?
        """, (product_price,))
        rows = cursor.fetchall()
        products = []
        for row in rows:
            products.append(Product(row[0], row[1], row[2], row[3], row[4], row[5], row[6]))

        return products
    
    def get_product_by_name(self, product_type):
        cursor = self.db.cursor()
        cursor.execute("""
            SELECT category, sub_category, type, brand, specification, id, price
            FROM product WHERE type LIKE ?
        """, (f"%{product_type}%",))
    
        row = cursor.fetchone()
        if row:
            return Product(row[0], row[1], row[2], row[3], row[4], row[5], row[6])
        else:
            return None
        

    
