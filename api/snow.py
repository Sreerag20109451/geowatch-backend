import fastapi

from earthengine.snow import modis_snow_cover_global

snowrouter  = fastapi.APIRouter()

@snowrouter.get("/snow/")
async def snow():
    print("hgvg")
    modis_cover = modis_snow_cover_global(10)
    return {"message": "This is for snow", "modis_cover": modis_cover }