from flask import Flask,request, render_template,redirect, url_for
import csv
import os
from datetime import datetime
app=Flask(__name__)
DATA_FILE="data/voyage.csv"
os.makedirs("data", exist_ok=True)
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, mode='w',newline='',encoding='utf-8') as f:
        writer=csv.writer(f)
        writer.writerow(["Nom","Tel","Destination","Date depart","Date retour","Date inscription"])
@app.route("/")
def formulaire():
    return render_template("index.html")
@app.route("/soumettre", methods=["POST"])
def soumettre():
    nom=request.form["nom"]
    numero=request.form["numero"]
    destination=request.form["destination"]
    date_depart=request.form["date_depart"]
    date_retour=request.form["date_retour"]
    date_inscription=datetime.now().strftime("%Y-%m-%d%H:%M:%S") 
    with open(DATA_FILE, mode='r', encoding='utf-8') as f:
        writer=csv.writer(f)
        writer.writerow([nom,numero,destination,date_depart,date_retour,date_inscription])  

    return redirect(url_for("list"))
@app.route("/list")
def list():
    voyages=[]
    with open(DATA_FILE,mode='r',encoding='utf-8') as f:
        reader=csv.reader(f)
        next(reader)
        for row in reader:
            voyages.append(row)
    return render_template("list.html",voyages=voyages)
if __name__=="__main__":
 import os
 port=int(os.environ.get("PORT",5000)) 
 app.run(host='0.0.0.0',port=port, debug=True)       