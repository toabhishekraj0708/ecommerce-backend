class Product:
    def __init__(self, category, sub_category, type, brand, specification, id,price):
    
        self.category = category
        self.sub_category = sub_category
        self.type = type
        self.brand = brand
        self.specification = specification
        self.id = id
        self.price = price


    def __str__(self):
        return f"Product(category={self.category}, sub_category={self.sub_category}, type={self.type}, brand={self.brand}, specification={self.specification},id={self.id}, price={self.price})"

