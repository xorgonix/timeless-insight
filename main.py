from fastapi import FastAPI, Request, Form, Depends
from starlette.middleware.sessions import SessionMiddleware  # Import SessionMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from app.database import engine, Base, SessionLocal
from app.routes import user_router, main_router

app = FastAPI()

# Add SessionMiddleware for session management
app.add_middleware(SessionMiddleware, secret_key="your_secret_key_here")


# Create database tables (if using SQLAlchemy)
Base.metadata.create_all(bind=engine)

# Mount static files (e.g., CSS, JS, images)
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Include the routers
app.include_router(user_router.router, prefix="/user")
app.include_router(main_router.router)

# Set up Jinja2 templates
templates = Jinja2Templates(directory="app/templates")

# Dependency to get the database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Example route: Contact page (GET and POST)
@app.get("/contact", response_class=HTMLResponse)
async def contact(request: Request):
    return templates.TemplateResponse("contact.html", {"request": request})

@app.post("/contact", response_class=HTMLResponse)
async def submit_contact(
    request: Request,
    name: str = Form(...),
    email: str = Form(...),
    subject: str = Form(...),
    message: str = Form(...),
    db: Session = Depends(get_db)
):
    contact = Contact(name=name, email=email, subject=subject, message=message)
    db.add(contact)
    db.commit()
    return templates.TemplateResponse("contact_success.html", {"request": request})

# Main entry point to start the FastAPI app
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="localhost", port=8000, reload=True)
