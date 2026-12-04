from fastapi import FastAPI
from product import Product, ProductUpdate
from database_crud import sessionlocal, engine
import database_product

database_product.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def greet():
    return "electronics shop API started"

products = [
    Product(product_id=1, name="Samsung Galaxy S24", description="smartphone", price=65000, quantity=4),
    Product(product_id=2, name="OnePlus Nord CE 4", description="smartphone", price=25000, quantity=6)
]

@app.get("/products")
def get_products():
    return products

@app.get("/product/{product_id}")
def get_products_id(product_id: int):
    for product_item in products:
        if product_item.product_id == product_id:
            return product_item
    return "product not found"

@app.post("/product")
def add_products(product: Product):
    products.append(product)
    return product


@app.put("/product")
def update_products(product_id: int, product: Product):
    for i in range(len(products)):
        if products[i].product_id == product_id:
            products[i] = product
            return "product updated successfully"

    return "product not found"

@app.delete("/product")
def delete_products(product_id: int):
    for i in range(len(products)):
        if products[i].product_id == product_id:
            del(products[i])
            return "product deleted successfully"

    return "product not found"

@app.patch("/product")
def patch_product(product_id: int, product_update: ProductUpdate):
    update_data = product_update.model_dump(exclude_unset=True)
    for i in range(len(products)):
        if products[i].product_id == product_id:
            products[i] = products[i].model_copy(update=update_data)
            return products[i]
    return "product not found"
