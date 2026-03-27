from flask import Flask, render_template, request

import mysql.connector
import os
import random

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/Stu_Login")
def StuLogin():
    return render_template("Stu_Login.html")


@app.route("/UserLogin")
def UserLogin():
    return render_template("user.html")

@app.route("/Complaint")
def UserComp():
    return render_template("complaint.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")



@app.route("/ViewComplaint")
def ViewComp():
    conn = mysql.connector.connect(host="localhost",user="root",password="",db="complaint")
    cur = conn.cursor()
    cur.execute("SELECT * FROM complaints")
    data = cur.fetchall()
    conn.close()
    return render_template("dashboard.html", complaints=data)
    
@app.route("/submit2", methods=["GET","POST"])
def submit2():
    fname = request.form["Username"]
    lname = request.form["Password"]

    conn = mysql.connector.connect(host="localhost",user="root",password="",db="complaint")
    cur = conn.cursor()

    sql="select *from student_login where username='"+fname+"' and password='"+lname+"'";
    cur.execute(sql);

    if(cur.fetchone()):
        return render_template("UserMenu.html");
    else:
        return render_template("Stu_Login.html")
    conn.commit()
    conn.close()

    

@app.route("/submit1", methods=["GET","POST"])
def submit1():
    fname = request.form["First_Name"]
    lname = request.form["Last_Name"]
    dept=request.form["dept"]
    year=request.form["year"]
    uname=request.form["Username"]
    pword=request.form["Password"]
    
    conn = mysql.connector.connect(host="localhost",user="root",password="",db="complaint")
    cur = conn.cursor()

    sql="insert into student_login values('"+fname+"','"+lname+"','"+dept+"','"+uname+"','"+pword+"','"+year+"')";
    cur.execute(sql);
    conn.commit()
    conn.close()

    return (render_template("user.html"));

@app.route("/submit", methods=["GET","POST"])
def submit():

    name = request.form["name"]
    email = request.form["email"]
    complaint = request.form["complaint"]

    file = request.files["image"]

    filename = ""

    if file:
        filename = file.filename
        file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

    complaint_id = "WC" + str(random.randint(10000,99999))

    #conn = sqlite3.connect("database.db")
    conn = mysql.connector.connect(host="localhost",user="root",password="",db="complaint")
    cur = conn.cursor()

    #cur.execute("INSERT INTO complaints(complaint_id,name,email,complaint,image) VALUES (?,?,?,?,?)",(complaint_id,name,email,complaint,filename))
    sql="insert into complaints(complaint_id,name,email,complaint,image) values ('"+complaint_id+"','"+name+"','"+email+"','"+complaint+"','"+filename+"');"
    cur.execute(sql);
    print(sql);
    conn.commit()
    conn.close()

    return render_template("success.html", cid=complaint_id)


@app.route("/admin")
def admin():
    return render_template("admin_login.html")


@app.route("/login", methods=["GET","POST"])
def login():

    username = request.form["username"]
    password = request.form["password"]

    if username == "admin" and password == "1234":

        #conn = .connect("database.db")
        conn = mysql.connector.connect(host="localhost",user="root",password="",db="complaint")
        cur = conn.cursor()

        cur.execute("SELECT * FROM complaints")
        data = cur.fetchall()

        conn.close()

        return render_template("dashboard.html", complaints=data)

    return render_template("invalid_admin.html")


if __name__ == "__main__":
    app.run()
