from model import DiscountModel 
from sqlalchemy.orm import Session 
from sqlalchemy.sql import func


def delete_soft(db: Session, id_to_delete: int):
    the_discount = db.query(DiscountModel).filter(DiscountModel.id == id_to_delete).first()
    if the_discount:
        if the_discount.is_activate:
            return 400 
        if the_discount.is_delete:
            return 409
        else:
            the_discount.is_delete = True 
            the_discount.delete_at = func.now()
            db.commit()
            return True 
    return False     
        
        
    