#topic parameter with type

from fastapi import FastAPI

app = FastAPI()


#int type
# @app.get('/product/{product_id}')

# async def single_product(product_id:int):
#   return {'message':"single product id data",'product_id':product_id}


#str type

@app.get('/product/{product_title}')

async def single_product(product_title:str):
  return {'message':"single product id data",'product_id':product_title}