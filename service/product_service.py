import uuid
from dao.product_repository import ProductRepository
from model.product import Product

class ProductService:
     def __init__(self, product_repository:ProductRepository):
         self.product_repository = product_repository

     def create_product(self, category, sub_category, type, brand, specification,price):
            prod_id = str(uuid.uuid4())
            product_data = Product(
            
                category=category,
                sub_category=sub_category,
                type=type,
                brand=brand,
                specification=specification,
                id=prod_id,
                price=price
            )
            self.product_repository.create_product(product_data)
            return product_data
         
     def update_product(self, product_id,  category, sub_category, type, brand, specification, price ):
            product_data = Product(
            
                category=category,
                sub_category=sub_category,
                type=type,
                brand=brand,
                specification=specification,
                id=product_id,
                price=price
            )
            self.product_repository.update_product(product_id, product_data)
            return product_data
        
     def delete_product(self, product_id):
            return self.product_repository.delete_product(product_id)      
         
     def get_product_by_id(self, product_id):
            return self.product_repository.get_product_by_id(product_id)
         
     def get_product_by_name(self, product_name):
            return self.product_repository.get_product_by_name(product_name)

     def display_products_by_price(self, product_price):
            return self.product_repository.display_products_by_price(product_price)
     def get_all_products(self):
            return self.product_repository.get_all_products()
     






         
