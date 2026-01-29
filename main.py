import sys
import os
import json
passwords_file="main.json"
def load_file():
    with open(passwords_file) as file:
        return json.load(file)
def save(new_json):
    with open(passwords_file , "w") as file:
        json.dump(new_json,file,indent=4)
def add_new(website,username,password):
    js=load_file()
    new_id={"Website":website,"Username":username,"Password":password}
    js.append(new_id)
    save(js)
