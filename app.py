from flask import Flask, render_template, redirect, request
from product_list import product as pro_list

app = Flask(__name__)


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/about")
def about():
    return ("<center><h1>About Page</h1></center>")


@app.get("/api/products")
def products():
    return pro_list


@app.get("/home")
def redir_home():
    return  redirect("/")

@app.get("/product/<id>/<price>")
def get_product(id, price):
    assert False, f"Id: {id}, Price: {price}"
    return  redirect("/")



@app.get("/product-q")
def get_q_product():
    id = request.args.get("id")
    price = request.args.get("price")
    assert False, f"Id: {id}, Price: {price}"
    return  redirect("/")



