from fastapi import FastAPI,Request
from mockProd import products
from dtos import ProductDTO
app = FastAPI() # FastAPI is an object stored in variable app

@app.get("/") # This is a decorator that tells FastAPI that the function below is the handler for GET requests to the root URL ("/")
def home():
    return "hello"

@app.get("/products") # This is a decorator that tells FastAPI that the function below is the handler for GET requests to the "/products" URL
def get_products():
    return products

# path params

@app.get("/products/{product_id}") # This is a decorator that tells FastAPI that the function below is the handler for GET requests to the "/products/{product_id}" URL, where {product_id} is a path parameter
def get_product(product_id: int): # The function takes a parameter product_id of type int
    for prod in products:
        if prod.get("id")==product_id:
            return prod
    return {"error": "product not found"}

# query params

@app.get("/greet")
def greet(name: str,age:int): # The function takes a parameter name of type str, which is a query parameter
    return f"Hello {name}! You are {age} years old."

@app.get("/search")
def search(request:Request): # The function takes a parameter request of type Request, which is an object that contains information about the incoming HTTP request
    query_params = request.query_params # We can access the query parameters from the request object
    return f"hello {query_params.get('name')} baby! You are {query_params.get('age')} years old." # We return the query parameters as a response


# POST REQUEST
@app.post("/create_product")
def create_product(product_data:ProductDTO):
    product_data=product_data.model_dump() # Convert the ProductDTO object to a dictionary
    products.append(product_data) # Append the new product data to the products list
    return products


# PUT REQUEST
@app.put("/update_product/{product_id}")
def update_product(product_id: int, updated_data: ProductDTO):
    for index,one_prod in enumerate(products):
        if one_prod.get("id") == product_id:
            updated_data = updated_data.model_dump() # Convert the ProductDTO object to a dictionary
            products[index] = updated_data # Update the product data in the products list
            return  {product_id: products[index]} # Return the updated product data
    return {"error": "product not found"}

# DELETE REQUEST
@app.delete("/delete_product/{product_id}")
def delete_product(product_id: int):
    for index,one_prod in enumerate(products):
        if one_prod.get("id") == product_id:
            deleted_product = products.pop(index) # Remove the product from the products list and store it in a variable
            return {"deleted_product": deleted_product} # Return the deleted product data
    return {"error": "product not found"}