import ee
from utility.earthengineutilities import create_date_range

"""
Create recent composite of Modis snow cover
args: delta 
returns : Recent modis snow cover

 """

def modis_snow_cover_global(delta):
    date_range = create_date_range(delta)
    modis = ee.ImageCollection("MODIS/061/MOD10A1")
    filtered_modis = modis.filterDate(date_range).median()
    # vis_params  = { 'min' : 0 , 'max' : 100, 'palette' : ['red' , 'green' , 'blue', 'white'] }
    return  filtered_modis

