from fastapi import APIRouter, Depends, HTTPException, Request, Form, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from typing import Optional
from app.database import get_db
from app.models import User, UserCreate
from app import crud
from app.auth import get_password_hash, verify_password, create_access_token

# Create the APIRouter instance
router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

# Login page route (GET request)
@router.get("/login", response_class=HTMLResponse, name="login_get")
async def login_get(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})





# Login route for form submission (POST request)
@router.post("/login", name="login_post")
async def login_post(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    # Fetch the user by email
    user = crud.get_user_by_email(db, email)

    # Verify the user exists and the password is correct
    if user is None or not verify_password(password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Generate a JWT token
    access_token = create_access_token(data={"sub": user.email})

    return {"access_token": access_token, "token_type": "bearer"}



# Registration page route (GET request)
@router.get("/register", response_class=HTMLResponse, name="register_get")
async def register_get(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})

# Registration route for form submission (POST request)
@router.post("/register", name="register_post")
async def register_post(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    first_name: str = Form(...),
    last_name: str = Form(...),
    db: Session = Depends(get_db)
):
    print(f"Received data: email={email}, first_name={first_name}, last_name={last_name}, password={password}")

    # Hash the password
    hashed_password = get_password_hash(password)
    print(f"Hashed password: {hashed_password}")

    # Create UserCreate instance
    user = UserCreate(
        email=email,
        password=hashed_password,  # Store the hashed password
        first_name=first_name,
        last_name=last_name
    )

    print(f"UserCreate instance: {user}")

    # Attempt to create the user in the database
    try:
        db_user = crud.create_user(db, user)
        print(f"User created: {db_user}")
    except Exception as e:
        print(f"Error creating user: {e}")
        raise HTTPException(status_code=400, detail="User already exists or error occurred.")

    return RedirectResponse(url="/user/login", status_code=303)




# Profile page route (GET request)
@router.get("/profile", response_class=HTMLResponse, name="profile")
async def profile(request: Request, db: Session = Depends(get_db)):
    # Fetch user profile logic here
    user = crud.get_user(db, user_id=1)  # Use actual user authentication
    return templates.TemplateResponse("profile.html", {"request": request, "user": user})

# Edit profile page route (GET request)
@router.get("/edit-profile", response_class=HTMLResponse, name="edit_profile_get")
async def edit_profile_get(request: Request, db: Session = Depends(get_db)):
    user = crud.get_user(db, user_id=1)  # Use actual user authentication
    return templates.TemplateResponse("edit_profile.html", {"request": request, "user": user})

# Edit profile form submission route (POST request)
@router.post("/edit-profile", name="edit_profile_post")
async def edit_profile_post(
    request: Request,
    first_name: str = Form(...),
    last_name: str = Form(...),
    birth_date: str = Form(None),
    birth_time: str = Form(None),
    location: str = Form(None),
    db: Session = Depends(get_db)
):
    user_update = UserUpdate(
        first_name=first_name,
        last_name=last_name,
        birth_date=birth_date,
        birth_time=birth_time,
        location=location
    )
    updated_user = crud.update_user(db, user_id=1, user=user_update)  # Use actual user authentication
    return RedirectResponse(url="/user/profile", status_code=303)
