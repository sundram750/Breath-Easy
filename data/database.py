import os
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime, date

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "patients.db")
engine = create_engine(f"sqlite:///{DB_PATH}", echo=False)
Base = declarative_base()

class Patient(Base):
    __tablename__ = 'patient'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), default="Patient")
    city = Column(String(50))
    age_group = Column(String(20))
    severity = Column(String(20))
    medication = Column(String(50))

class DailyLog(Base):
    __tablename__ = 'daily_log'
    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(Integer)
    log_date = Column(DateTime, default=datetime.utcnow)
    inhaler_uses = Column(Integer, default=0)
    symptom_severity = Column(Integer, default=1)  # 1-10
    pef_reading = Column(Float, nullable=True)
    risk_tier_displayed = Column(String(20))

Base.metadata.create_all(engine)
SessionLocal = sessionmaker(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        return db
    finally:
        db.close()
