from fastapi import FastAPI
from models import Product
app = FastAPI()

@app.get('/')
def greet():
    return "Hello World"

products = [
    Product(id=1,name="phone",description="128 GB",price=99,quantity=10),
    Product(id=2,name="Laptop",description="Gaming laptop",price=9999,quantity=2),
    Product(id=2,name="Tab",description="Smart Tab",price=8999,quantity=2),
    Product(id=2,name="Speakers",description="Smart Speakers",price=5999,quantity=2)
]

@app.get('/products')
def get_all_products():
    return products

@app.get('/product/{id}')
def get_a_product_by_id(id: int):
    for product in products:
        if product.id == id:
            return product

    return "product not found"
