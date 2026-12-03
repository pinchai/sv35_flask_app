from flask import Flask, render_template, redirect, request
from product_list import product as pro_list

app = Flask(__name__)

# product
# create
# update
# delete
# get (filter by id, price, name)

@app.get("/")
def index():
    return render_template("index.html")


@app.get("/add")
def add():
    return render_template("add.html")

@app.get("/edit")
def edit():
    return render_template("edit.html")

@app.get("/confirm-delete")
def confirm_delete():
    return render_template("confirm_delete.html")



