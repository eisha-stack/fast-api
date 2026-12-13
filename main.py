from fastapi import FastAPI
from models import Product
app = FastAPI()

@app.get('/')
def greet():
    return "Hello World"

products = [
    Product(1,"phone","128 GB",99,10),
    Product(2,"Laptop","Gaming laptop",9999,2)
]

@app.get('/products')
def get_all_products():
    return products