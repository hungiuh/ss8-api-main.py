from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel,Field
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title = "Shipments API"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],    
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

carriers = [
    {"id": 1, "code": "GHN", "name": "Giao Hang Nhanh", "max_weight_capacity": 5000, "status": "ACTIVE"},
    {"id": 2, "code": "GHTK", "name": "Giao Hang Tiet Kiem", "max_weight_capacity": 3000, "status": "ACTIVE"},
    {"id": 3, "code": "VTP", "name": "Viettel Post", "max_weight_capacity": 10000, "status": "SUSPENDED"}
]

shipments = [
    {
        "id": 1,
        "carrier_id": 1,
        "order_reference": "ORD-2026-001",
        "total_weight": 4200,
        "dispatch_date": "2026-07-01",
        "shift": "MORNING"
    }
]

class Carrier(BaseModel):
    id: int = Field(...,gt = 0)
    code: str = Field(...)
    name: str = Field(...)
    max_weight_capacity: int = Field(...,gt = 0)
    status: str = Field(default = "ACTIVE")

class Shipment(BaseModel):
    id: int = Field(...,gt = 0)
    carrier_id: int = Field(...,gt = 0)
    order_reference: str = Field(...)
    total_weight: int = Field(...,gt = 0)
    dispatch_date: str = Field(...)
    shift: str = Field(...)



@app.post("/carriers", tags=["OK_VIP"],status_code=status.HTTP_201_CREATED)
def new_carriers(carier: Carrier):
    carriers.append(carier.model_dump())

@app.get("/carriers", tags=["OK_VIP"],status_code=status.HTTP_200_OK)
def get_carriers():
    return {"message": "Carriers List",
            "data": carriers}
@app.get("/carriers/{id}", tags=["OK_VIP"],status_code=status.HTTP_200_OK)
def get_carrier(id: int):
    for carrier in carriers:
        if carrier["id"] == id:
            return carrier
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,)

@app.put("/carriers/{id}", tags=["OK_VIP"],status_code=status.HTTP_200_OK)
def update_carrier(id: int, carriera: Carrier):
    for i, carrier in enumerate(carriers) :
        if carrier["id"] == id:
            carriers[i] = carriera.model_dump()
            return carrier
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,)

@app.delete("/carriers/{id}", tags=["OK_VIP"],status_code=status.HTTP_204_NO_CONTENT)
def delete_carrier(id: int):
    for carrier in carriers:
        if carrier["id"] == id:
            carriers.remove(carrier)
            return carrier
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,)

@app.post("/shipments", tags=["OK_VIP"],status_code=status.HTTP_201_CREATED)
def new_shipments(shipment: Shipment):
    shipments.append(shipment.model_dump())
    return shipment

@app.get("/shipments", tags=["OK_VIP"],status_code=status.HTTP_200_OK)
def get_shipments():
    return {"message": "Shipments List",
            "data": shipments}


