# Topic is Query parameter 

#Question : What is query parameter :
#Answer is when we doesnot give any path in url routing then we directly gives on a function then it is a query parameter
from fastapi import FastAPI

app = FastAPI()


# single 
# @app.get('/products')
# async def proudcts(category:str):
#   return {'status':"ok",'category':category}
#its url http://127.0.0.1:8000/products?category=books



#mutliple query
# @app.get('/products')
# async def proudcts(category:str,limit:int):
#   return {'status':"ok",'category':category,'limit':limit}
# its urls http://127.0.0.1:8000/products?category=books&limit=1



#defailt  query
# @app.get('/products')
# async def proudcts(category:str,limit:int=8):
#   return {'status':"ok",'category':category,'limit':limit}



#optional query
# @app.get('/products')
# async def proudcts(limit:int=8,category:str | None=None,):
#    return {'status':"ok",'category':category,'limit':limit}
 #its url http://127.0.0.1:8000/products?limit=2
 

#both path  and query

@app.get('/products/{product_id}')
async def proudcts(product_id:int,category:str):
   return {'status':"ok",'category':category,'product_id':product_id}
