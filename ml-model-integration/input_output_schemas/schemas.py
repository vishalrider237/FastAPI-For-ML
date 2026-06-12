from pydantic import BaseModel, Field,StrictInt

class InputSchema(BaseModel):
    longitude: float = Field(..., description="Longitude of the location")
    latitude: float = Field(..., description="Latitude of the location")
    housing_median_age:StrictInt = Field(...,gt=0, description="Median age of the houses in the area")
    total_rooms: StrictInt = Field(...,gt=0, description="Total number of rooms in the area")
    total_bedrooms: StrictInt = Field(...,gt=0, description="Total number of bedrooms in the area")
    population: StrictInt = Field(...,gt=0, description="Population of the area")
    households: StrictInt = Field(...,gt=0, description="Number of households in the area")
    median_income: float = Field(..., gt=0, description="Median income of the households in the area")
    
class OutputSchema(BaseModel):
    predicted_price: float 