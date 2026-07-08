from sqlalchemy.orm import Session
from models import ShipmentModel
from fastapi import HTTPException, status

def create_shipment_service(tracking_number: str, db: Session):
    checking_exiting = db.query(ShipmentModel).filter(ShipmentModel.tracking_number==tracking_number).first()
    if checking_exiting:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, 'Mã dơn đã tồn tại')
    new_shipment=ShipmentModel(tracking_number=tracking_number)
    db.add(new_shipment)
    db.commit()
    db.refresh(new_shipment)
    return new_shipment

def get_all_shipment_service(db:Session):
    db_shipments = db.query(ShipmentModel).all()
    return db_shipments