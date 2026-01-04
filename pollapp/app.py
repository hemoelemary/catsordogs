from flask import Flask,render_template,request

app = Flask(__name__)

@app.route("/",methods=["POST","GET"])
def index():
    return render_template("index.html")

DOGS = 0
CATS = 0

@app.route("/vote",methods=["POST","GET"])
def votes():
    global DOGS, CATS
    animal = request.form.get("animal")
    if animal =="cats":
        CATS+=1
    elif animal == "dogs":
        DOGS+=1
    else:
        return render_template("error.html",message="choose one please:cat or dog")
    total = DOGS+CATS
    dogs_percent = round((DOGS/total)*100,1)
    cats_percent = round((CATS/total)*100,1)

    return render_template("vote.html",dogs_percent=dogs_percent,cats_percent=cats_percent,dogs_votes=DOGS,cats_votes=CATS)

