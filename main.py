#main.py
from fastapi import FastAPI,Request,Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from datetime import date
from starlette.middleware.sessions import SessionMiddleware
from config import SESSION_SECRET_KEY
import models

from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

app= FastAPI()
app.add_middleware(SessionMiddleware, secret_key=SESSION_SECRET_KEY)
app.mount ("/static", StaticFiles(directory="static"),name="static")
templates = Jinja2Templates(directory="templates")

class UserCreate(BaseModel):
    user_name:str
    dob:date
    course:str
    email:str
    phone:str

@app.get("/signup")
def show_signup_form(request:Request):
    return templates.TemplateResponse(request=request, name="signup.html")    

@app.post("/signup")
def signup_user(request:Request,email:str =Form(...),password:str= Form(...)):
    result = models.create_user_account(email, password)
    if result["message"] == "Email Taken":
        return templates.TemplateResponse(request=request, name="signup.html", context={"message": "Email already registered", "message_type": "error"})
    else:
        return templates.TemplateResponse(request=request, name="signup.html", context={"message": "Signup successful! Please log in.", "message_type": "success"})
    
@app.get("/login")
def show_login_form(request:Request):
    return templates.TemplateResponse(request=request, name="login.html") 

@app.post("/login")
def login_user(request:Request,email:str =Form(...),password:str= Form(...)):
    result = models.verify_user(email, password)
    if result["message"] == "Login successful":
        request.session["user_id"] = result["id"]
        return RedirectResponse("/register", status_code=303)
    else:
        return templates.TemplateResponse(request=request, name="login.html", context={"message": result["message"], "message_type": result.get("message_type","")})
    
@app.get("/register")
def show_register_form(request:Request):
    if "user_id" not in request.session:
        return RedirectResponse("/login", status_code=303)
    return templates.TemplateResponse(request=request, name="register.html")

@app.post("/register")
def register_user(
    request:Request,
    user_name:str =Form(...),
    dob:date= Form(...),
    course:str= Form(...),
    phone:str= Form(...)
):
    if not models.is_valid_dob(dob):
        return templates.TemplateResponse(request=request, name="register.html", context={"message": "Invalid date of birth", "message_type": "error"})
    models.insert_data(user_name,dob,course,phone)
    return templates.TemplateResponse(
        request=request,name="register.html",context={"message": "User registered successfully!", "message_type": "success"})
    

@app.get("/users")
def show_users(request: Request):
    if "user_id" not in request.session:
        return RedirectResponse("/login", status_code=303)
    users = models.get_all_users()
    #print(users)
    return templates.TemplateResponse(request=request,name="users.html",context={"records": users})

# @app.get("/user")
# def search_user(request: Request, user_name:str):
#     user = models.get_user_by_id(user_name)
#     records = [user] if user else []
#     return templates.TemplateResponse(
#         request=request,name="users.html",context={"records": records, "searched_id": user_name})

@app.post("/user")
def search_user(request: Request, id:int = Form(...)):
    user = models.get_user_by_id(id)
    if user:
        records = [user]    
    else:
        records = []
    return templates.TemplateResponse(request=request,name="users.html",context={"records": records, "searched_id": id})

@app.get("/update/{id}")
def edit_user(id: int, request: Request):
    if "user_id" not in request.session:
        return RedirectResponse("/login", status_code=303)
    user = models.get_user_by_id(id)
    #print("user",user)
    return templates.TemplateResponse(request=request, name="edit.html",context={"user": user})

@app.post("/update/{id}")
def update_user(
    id: int,
    user_name: str = Form(...),
    dob: date = Form(...),
    course: str = Form(...),
    phone: int = Form(...)
):
    models.update_user(id,user_name,dob,course,phone)
    return RedirectResponse("/users", status_code=303)

@app.post("/delete/{id}")
def delete_user_form(id: int):
    models.delete_user(id)
    return RedirectResponse("/users", status_code=303)

@app.get("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse("/login", status_code=303)
