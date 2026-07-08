from sqlalchemy.orm import Session
from fastapi import FastAPI,  Depends
from database import get_db, engine
from models import ShipmentModel, Base
from services import create_shipment_service, get_all_shipment_service

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post('/shipments')
def create_shipment(tracking_number: str, db: Session = Depends(get_db)):
    data = create_shipment_service(tracking_number, db)
    return {
        'message': 'Success',
        'data': data
        }
    
@app.get('/shipments')
def get_all_shipment(db:Session = Depends(get_db)):
    data = get_all_shipment_service(db)
    return {
        'message': 'Success',
        'data': data
        }