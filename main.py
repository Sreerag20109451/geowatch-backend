import ee
from api.snow import snowrouter

from fastapi import FastAPI

app = FastAPI()



app.include_router(snowrouter)



@app.get("/")
def read_root():
    return {"Hello": "World"}

