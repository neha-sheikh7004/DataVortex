from fastapi import FastAPI
from app.api.v1.router import api_router

app = FastAPI(
    title = "DataVortex API" , 
    description = "Automated Data Analytic and Visualization Platform"  ,
    version = "0.1.0" , 
)

@app.get("/" , tags = {"Root"})
def root():
    return {
        "Success" : True, 
        "Status" : "healthy" ,
        "Service" : "DataVortex Backend" ,
    }

app.include_router(
    api_router, 
    prefix = "/api/v1"
)