import strawberry
from strawberry.fastapi import GraphQLRouter
from . import models, database
from sqlalchemy.orm import Session

@strawberry.type
class Patient:
    id: int
    name: str
    age: int
    condition: str

def get_db_session():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@strawberry.type
class Query:
    @strawberry.field
    def patients(self, info) -> list[Patient]:
        db: Session = next(get_db_session())
        patients = db.query(models.Patient).all()
        return [Patient(id=p.id, name=p.name, age=p.age, condition=p.condition) for p in patients]

schema = strawberry.Schema(query=Query)
router = GraphQLRouter(schema)
