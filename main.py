from fastapi import FastAPI, HTTPException,Depends, Query
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base


import models
import crud
import schemas

# Create database tables
Base.metadata.create_all(bind = engine)

app = FastAPI()

# Dependency to get DB session 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get('/')
async def root():
    return{'Message':' Welcome to gym registration'}

# User registration 
@app.post('/user-registration')
async def user_registration(user_data: schemas.Gym_Membership, db: Session = Depends(get_db)):
    # Check if the user already exist
    existing_user = crud.get_user_by_email(db, user_data.email)
    if existing_user:
        raise HTTPException(status_code= 400, detail= 'Email already registered. ')

    # Add user
    user = crud.create_user(db, user_data)
    return {'Message': f'The user{user.name} has been registered sucessfully. '}

# Get all users
@app.get('/get-users')
async def get_all_users(db: Session = Depends(get_db)):
    users = crud.get_all_users(db)
    return {'All users':list(users)}

# update registration info
@app.put('/update-registration')
async def update_user(user_name: str, user_email: str, update:schemas.Gym_Membership, db: Session = Depends(get_db)):
    # Check if the user already exist
    users = crud.get_all_users(db, name = user_name, email = user_email)

    if not users or users.user_email!= user_email:
        raise  HTTPException(status_code=404, detail= 'User not found with give name and email. ')
    
    users.name = update.name
    users.email = update.email
    users.address = update.address
    users.post_code = update.post_code
    users.city = update.city
    users.date_birth = update.date_birth

    db.commit()
    db.refresh(users)

    return {
        'Message': f' The registration {users.name} has been updated successfully. ',
        'user': {
            'id': users.user_id,
            'name': users.name,
            'address': users.address,
            'post_code': users.post_code,
            'city': users.city,
            'date_birth': users.date_birth
       }

    }

# Delete user
@app.delete('/delete-user')
async def delete_user(user_id: str, user_name: str, user_email: str, db: Session = Depends(get_db)):
    # Check if user exist first 
    users = crud.get_user_by_name(db, name = user_name, email = user_email)

    if not users or users.user_id!= user_id:
        raise HTTPException(status_code= 404, detail= ' User not found, enable to delete. ')
    
    db.delete(users)
    db.commit()

    return {'Message': f' The user {users.name} with {users.email} has been deleted successfully. '}


