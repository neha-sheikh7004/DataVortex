from fastapi import FastAPI

app = FastAPI(
    title = "DataVortex API" , 
    description = "Automated Data Analytic and Visualization Platform"  ,
    version = "0.1.0" , 
)

@app.get("/")
def root():
    return {
        "Success" : True, 
        "Status" : "healthy" ,
        "Service" : "DataVortex Backend" ,
    }

@app.get("/health") 
def health_check():
    return {
        "Success" : True, 
        "Status" : "healthy" ,
        "Service" : "DataVortex Backend" ,
    }