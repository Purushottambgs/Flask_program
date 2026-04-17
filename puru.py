from flask import Flask, render_template, request

app= Flask(__name__)
@app.route('/')
def namep():
    return render_template('purulogin.html')

@app.route("/register")
def registration():
    return render_template("pururegistration.html")

@app.route('/ perform_registration', methods=['post'])
def perform_regisration():
    name=request.form.get('user_ka_name')
    email=request.form.get('user_ka_email')
    password=request.form.get('user_ka_password')
    return name+ " "+ email + " "+password

if (__name__)=="__main__":
    app.run(debug=True)