from sqlalchemy.orm import Session
import models, schemas
from security import hash_password

# create a new user in the database 

def create_user(db:Session, user: schemas.Gym_Membership):
    db_user = models.Registration(
    name = user.name,
    email = user.email,
    address = user.address,
    post_code = user.post_code,
    city = user.city,
    date_birth = user.date_birth,
    password = hash_password(user.password)
    )

# Add session, save into the database, refresh database and return to the saved user 
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# Fetch users by their email 
def get_user_by_email(db:Session, email: str):
    return db.query(models.Registration).filter(models.Registration.email == email). first()

# Fetch users by their name
def get_user_by_name(db: Session, name: str, address: str):
    return db.query(models.Registration).filter(models.Registration.name == name, models.Registration.address == address). first()

# Fetch users by id
def get_user_by_id(db: Session, user_id: str):
    return db.query(models.Registration).filter(models.Registration.user_id == user_id)

# Fetch all users
def get_all_users(db:Session):
    return db.query(models.Registration).all()

