from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


products=[
    {"id":1,"product_name":"cam","price":2000},
    {"id":2,"product_name":"táo","price":22200}
]

@app.get("/")
def welcome():
    return "xin chao"


#lấy toàn bộ sp
@app.get("/products")
def get_product():
    return {"message":"lấy danh sách sp thành công",
            "data":products}

#lấy sp theo id
@app.get("/products/{product_id}")
def get_product(product_id : int):
    for product in products:
        if product["id"]==product_id:
            return {"message":"lấy danh sách sp thành công", "data":product}
        return {"message":"không tìm thấy sp", "data":[]}



#thêm mới sp
class ProductCreateRequest(BaseModel):
    id:int
    product_name:str
    price:int


@app.post("/products")
def create_product(product_request:ProductCreateRequest):
    converted_request=product_request.model_dump()
    #ktra trung ten
    for product in products:
        if product["product_name"]== converted_request["product_name"]:
            return"sp đã tồn tại"
    #thêm vào list
    products.append(converted_request)
    return {"message":"thêm mới  sp thành công", "data":converted_request}


#cập nhật sản phẩm
class ProductUpdateRequest(BaseModel):
    product_name:str
    price:int
@app.put("/products/{product_id}")
def update_product(product_id: int, product_request: ProductUpdateRequest):
    converted_request = product_request.model_dump()
    for index, product in enumerate(products):
        if product["id"] == product_id:
            converted_request["id"] = product_id 
            products[index] = converted_request
            return {"message": "Cập nhật vào danh sách products thành công", "data": products[index]}
    return {"message": "Không tìm thấy sản phẩm", "data": []}

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    # Tìm kiếm thông tin của sản phẩm trong List
    for index, product in enumerate(products):
        if product["id"] == product_id:
            products.pop(index)

            return {
                "message": "Xóa sản phẩm thành công",
                "data": None
            }

    return {
        "message": f"Không tìm thấy thông tin sản phẩm có id = {product_id}",
        "data": None,
    }