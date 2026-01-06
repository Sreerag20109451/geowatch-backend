import fastapi

snowrouter  = fastapi.APIRouter()

@snowrouter.get("/snow/")
async def snow():
    return {"message": "This is for snow"}