from flask import Flask, render_template, request, session, redirect
from datetime import datetime
app = Flask(__name__)
app.secret_key = "dev-secret"

# / → Home page (welcome message).
@app.route("/")
def home():
    return render_template("home.html")   #welcome message

#/sign → Form to enter name.
@app.route("/sign", methods=["GET", "POST"])
def sign():
   if request.method == "POST":
     #receive name 
     name = request.form["name"]
     # add time
     entry = {"name": name, "time": datetime.now().strftime("%H:%M:%S")}
     #sorting name in session
     guestbook = session.get("guestbook", [])
     guestbook.insert(0, entry)
     session["guestbook"] = guestbook
     
     return redirect("/guestbook")
   return render_template("sign.html")

#/guestbook → Display all signed names.
@app.route("/guestbook")
def guestbook():
    guestbook = session.get("guestbook",[])
    return render_template("guestbook.html", guestbook=guestbook) 


#/clear → Clear all names (reset).
@app.route("/clear")
def clear():
    session["guestbook"] = []  
    return redirect("/guestbook")

if __name__ == "__main__":
    app.run(debug=True)
