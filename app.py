from flask import Flask, render_template,  request, redirect, url_for 
from flask_sqlalchemy import SQLAlchemy 

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'  # Creates db in project folder 
db = SQLAlchemy(app) 
 
# Define a Model (Example: Blog Post) 
class Post(db.Model): 
    id = db.Column(db.Integer, primary_key=True) 
    title = db.Column(db.String(100), nullable=False) 
    content = db.Column(db.Text, nullable=False) 
 
# Create the database 
with app.app_context(): 
    db.create_all() 

@app.route("/add", methods=["POST"]) 
def add_post(): 
    title = request.form.get("title") 
    content = request.form.get("content") 
    new_post = Post(title=title, content=content)
    db.session.add(new_post) 
    db.session.commit() 
    return redirect(url_for("home"))

@app.route("/delete/<int:post_id>") 
def delete_post(post_id): 
   post = Post.query.get_or_404(post_id) 
   db.session.delete(post) 
   db.session.commit() 
   return redirect(url_for("home"))    

@app.route("/")
def home():
 posts = Post.query.all() 
 return render_template("index.html",  posts=posts)

@app.route("/user")
def user(name):
 return render_template("user.html")

@app.route('/gallery')
def gallery():
 return render_template("gallery.html")

@app.route('/contacts')
def contacts():
 return render_template("contacts.html")

@app.route('/about')
def about():
    return render_template("about.html")

if __name__ == "__main__":
 app.run(debug=True, port=8080)
