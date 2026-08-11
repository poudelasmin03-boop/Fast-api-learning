# topic -> order

from fastapi import FastAPI

app = FastAPI()

@app.get('/product/rood_note')
async def single_product_static():
  return {'message':'single product'}
# for a static it must be run first

@app.get('/product/{product_id}')
async def single_product(product_id:int):
  return {'message':'single product','product':product_id}

