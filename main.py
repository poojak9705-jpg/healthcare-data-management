from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import models, database, graphql_router

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Healthcare Analytics Platform")

# REST Endpoint Example
@app.get("/patients/")
def read_patients(skip: int = 0, limit: int = 10, db: Session = Depends(database.get_db)):
    return db.query(models.Patient).offset(skip).limit(limit).all()

# GraphQL Endpoint
app.include_router(graphql_router.router, prefix="/graphql")
