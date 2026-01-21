from flask import Flask,render_template,request
from flask import current_app as app #Alias for current running app
#from .models import *
import datetime

@app.route("/") #it refers base url 127.0.0.1:5000
def home():
    return "<h2>Welcome to space app</h2>"

@app.route("/login",methods=["GET","POST"])
def user_login():
    if request.method=="POST":
        #do something
        user=request.form.get("uname")  
        pwd=request.form.get("pwd")
        if user=="iitm" and pwd=="12345":
            return "<h2>Hi,welcome to space app {user}</h2>"
        else:
            return "<h2>sorry could not load</h2>"
    
    return render_template("login.html")   #this is by defailt get method

@app.route("/register",methods=["GET","POST"])
def user_signup():
    return render_template("signup.html")

