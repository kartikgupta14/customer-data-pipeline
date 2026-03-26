from sqlalchemy import Column, String, Float, Date, DateTime
from database import Base

class Customer(Base):
    __tablename__ = "customers"
    __table_args__ = {"schema": "customer_data"}

    customer_id = Column(String, primary_key=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    phone = Column(String)
    address = Column(String)
    date_of_birth = Column(Date)
    account_balance = Column(Float)
    created_at = Column(DateTime)