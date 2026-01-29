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
def list_all():
    js=load_file()
    for users in js:
        print(f'Website: {users["Website"]} \nUsername : {users["Username"]} \nPassword : {users["Password"]}')
def list_user(website):
    js=load_file()
    for users in js:
        if users["Website"]==website:
            print(f'Website: {users["Website"]} \nUsername : {users["Username"]} \nPassword : {users["Password"]}')
def delete_user(website):
    js=load_file()
    new_js=list()
    for users in js:
        if users["Website"]!=website:
            new_js.append(users)
    save(new_js)

        
