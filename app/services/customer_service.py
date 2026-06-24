from sqlalchemy.orm import Session
from app.models.customer import Customer
from app.schemas.customer_schema import CustomerCreate

class CustomerService:

    @staticmethod
    def create_customer(db: Session, customer: CustomerCreate):
        new_customer = Customer(**customer.model_dump())
        db.add(new_customer)
        db.commit()
        db.refresh(new_customer)
        return new_customer

    @staticmethod
    def get_customers(db: Session):
        return db.query(Customer).all()

    @staticmethod
    def get_customer(db: Session, customer_id: int):
        return db.query(Customer).filter(Customer.id == customer_id).first()

    @staticmethod
    def update_customer(db: Session, customer_id: int, data: CustomerCreate):
        customer = db.query(Customer).filter(Customer.id == customer_id).first()

        if customer:
            customer.name = data.name
            customer.email = data.email
            customer.phone = data.phone
            db.commit()
            db.refresh(customer)

        return customer

    @staticmethod
    def delete_customer(db: Session, customer_id: int):
        customer = db.query(Customer).filter(Customer.id == customer_id).first()

        if customer:
            db.delete(customer)
            db.commit()

        return customer