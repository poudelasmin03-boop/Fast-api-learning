# here we use predefined type topic is predefine type


from fastapi import FastAPI
#using enum to to predefine
from enum import Enum
app = FastAPI()

class ProdcutCategory(str,Enum):
  books = "books"
  electronic = 'electronic'
  clothes = "clothes"
#only this option are used 
  
@app.get('/product/{category}')
async def all_products(category:ProdcutCategory):
  if category == ProdcutCategory.books:
    return {'msg':'books category is available','category':category}
  elif category.value == "clothes":
     return {'msg':'clothes category is available','category':category}
  else:
   return {'msg':'unknown data fetch'}