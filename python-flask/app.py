from flask import Flask, render_template, redirect, url_for
import requests
from login import login_bp
from upload import upload_bp
app = Flask(__name__)
app.secret_key = "super-secret-key" # required for session
app.config["UPLOAD_FOLDER"] = "uploads"

# register subpage
app.register_blueprint(login_bp)
app.register_blueprint(upload_bp)
@app.route("/")
def hello_world():

    print(url_for('get_user'))
    return render_template("index.html", name="Dipen", role="software engineer", skills=["Python", "Flask", "AWS"])
   
@app.route("/admin")
def get_admin():
    return "hello admin"

@app.get("/users")
def get_user():
    url = "https://jsonplaceholder.typicode.com/users/1"
    # urlInvalid = "https://jsonplaceholder.typicode.com/invalid"

    try:
        response = requests.get(url)
        # Timeout Request
        # response = requests.get(url,timeout=0.0001)
        
        # Force 404/Bad server error 
        # response = requests.get(urlInvalid)

        response.raise_for_status()

        if response.status_code == 200:
            # raise Exception("Raise Condition")
            data = response.json()
            print(data)
            print("User name:", data["name"])
            print("Email:", data["email"])
            return data
            
        else:
            print("Failed to fetch data")
    
    except requests.exceptions.HTTPError as e:
        print("HTTP error occurred:", e)
    except requests.exceptions.Timeout:
        print("Timeout error")
    except:
        print("Unhandle exception")
    finally:
        print("Finally the code")

def hello_world(name):
    if name == "admin":
        return redirect(url_for("get_admin"))
    return "hello world %s" %name
app.add_url_rule("/hello/<name>", "hello", hello_world)


@app.route("/blog/<int:postID>")
def show_blog(postID):
    return 'Blog Number %d' % postID

@app.route("/rev/<float:revNo>")
def revision(revNo):
    return 'Revision Number %f' % revNo

if __name__=="__main__":
    app.run('localhost','3000',debug='true')