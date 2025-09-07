from fastapi import FastAPI
from models import Product

# create object of fastAPI
app = FastAPI()

# all these funtions are async so we don't have to write it
# get data
@app.get("/")   # end-point
def greeting():
    return "Welcome to FAST API Learning journey!"

products = [
    Product(id=1, name="phone", description="budget phone", price=99, quantity=10),
    Product(id=2, name="laptop", description="budget laptop", price=199, quantity=100),
    Product(id=3, name="desktop", description="budget desktop", price=1999, quantity=10010),
]

@app.get("/products")
def get_all_products():
    # return "all_products"
    return products

# get particular data
@app.get("/products/{id}")   # dynamically passing id
def get_product_by_id(id: int): # (variable_name: data_type)
    for product in products:
        if product.id == id:
            return product
        
    return "product not found"

# add data
@app.post("/products")
def add_product(product: Product):  # product: Product => accepting the product data , type of Product
    products.append(product)
    return product

@app.put("/products")
def update_product(id: int, product: Product):
    for i in range(len(products)):
        if products[i].id == id:    # if product id matches with given id
            products[i] = product   # update that particular i'th product
            return "Product updated successfully!"
    return "No product found!"

@app.delete("/products")
def delete_product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return "Product deleted successfully!"
    return "No product found!"



