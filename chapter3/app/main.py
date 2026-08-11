from fastapi import FastAPI

app = FastAPI()

#get request
# read all product or Fetching all data
@app.get("/product")
async def product():
  return {'response':"all product"}



# read Data or fetch single data
@app.get("/product/{product_id}")
async def single_product(product_id:int):
  return {'message':"single product",'product_id':product_id}


#post method
@app.post("/product")
async def create_product(new_product:dict):
  return {'response':"all products"}  


#put it is used to update a complete data
@app.put("/product/{product_id}")
async def  update_product(new_update_product:dict,product_id):
  return {'response':"all products",'product':product_id,"productupdate":new_update_product}  



# delete 

@app.delete("/product/{product_id}")
async def delete_product(product_id:int):
  return {'message':"delte  product",'product_id':product_id}
