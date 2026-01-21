from flask import Flask
from backend.models import *
app=None #initially none


def init_app():     #initailsation module
    myapp=Flask(__name__) #obj of flask
    myapp.debug=True
    
    myapp.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///space.sqlite3"
    myapp.app_context().push()    #direct access to app by other modules(DB,authentication)
    
    db.init_app(myapp)#integrate the dtatabse with the app <object.method>
    print("my application started")
    return myapp


#remenber all controllers need to imported into the app.py for execution onn the browser
app=init_app()
from backend.controller import *   #to run the myapp.app_context().push() in the controller,py

if __name__=="__main__":
    app.run()
