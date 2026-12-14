#wap to make a user authenticated calculator where -
# a)user can sign up 
# b)login
# c)arithmetic oepration upon login 
# 4)logout

from flask import Flask, request , jsonify , send_from_directory
import secrets

app=Flask(__name__, static_folder="./frontend", static_url_path="")
users={}
sessions={}
@app.route("/")
def home():
    return send_from_directory(app.static_folder, "index.html")


# a)user can sign up 
@app.route("/signup/", methods =["POST"])
def signup():
    data = request.get_json()
    email = data.get("email", " ").strip().lower()

    if not email:
        return jsonify(error='email is mandatory')
    if email in users:
        return jsonify (message="user already registered")

    users[email]={"email":email}
    return jsonify (message = "signup successfull")
    

# b)login
@app.route("/login/", methods =["POST"])
def login ():
    data =request.get_json()
    email = data.get("email", "").strip().lower()

    if email not in users:
        return jsonify(error= "user is not registered") 


    token = secrets.token_hex(16)
    print(token)
    sessions[token]=email
    return jsonify (
        message = "Login Successfull", 
        token = token,
        email= email
        )


# c)arithmetic oepration upon login
# /operation/?num1=10,  
@app.route("/operation/")
def operation():
    token= request.headers.get("Authorization", "").replace("Bearer ", "")
    if token not in sessions:
        return jsonify(error ="please login first")

    try:
        num1= float(request.args.get("num1"))
        num2= float(request.args.get("num2"))
        op = request.args.get("operation")

    except(TypeError,ValueError):      #yet to be understood
        return jsonify(error="Please enter valid num")


    print(num1,num2,op)
    if op=="add":
        result= num1+num2
    elif op=="sub":
        result= num1-num2
    elif op=="multiply":
        result = num1*num2
    elif op=="divide":
            if num2 ==0:
                 return jsonify(error="cant divide")
            result = num1/num2
    else:
        return jsonify(error='Invalid')
    return jsonify (result= result)


# 4)logout
@app.route("/logout/", methods=["POST"])
def logout():
    token = request.headers.get("Authorization", "").replace("Bearer", "")
    if token not in sessions:
        return jsonify(error="Not logged in")

    del sessions[token]
    return jsonify(message="Logout Successful")

if __name__=="__main__":
    app.run(port=3000)


