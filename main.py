import sys
import os
import json
from cryptography.fernet import Fernet
passwords_file="main.json"
Key=b"eivlKmt9lrYUELIeHjOPfjpATIAUIhH8HiuPkAKKrZU="
fernet=Fernet(Key)
def load_file():
    with open(passwords_file) as file:
        return json.load(file)
def save(new_json):
    with open(passwords_file , "w") as file:
        json.dump(new_json,file,indent=4)

def password_encryption(password):
    encrypted=fernet.encrypt(password.encode())
    return encrypted.decode()

def password_decryption(encrypted_password) :
    decrypted = fernet.decrypt(encrypted_password.encode())
    return decrypted.decode()

def add_new(website,username,password):
    js=load_file()
    new_id={"Website":website,"Username":username,"Password":password_encryption(password)}
    js.append(new_id)
    save(js)

def list_all():
    js=load_file()
    for users in js:
        password=password_decryption(users["Password"])
        print(f'Website: {users["Website"]} \nUsername : {users["Username"]} \nPassword : {password}\n\n')

def list_user(website):
    js=load_file()
    for users in js:
        if users["Website"]==website:
            password= password=password_decryption(users["Password"])
            print(f'Website: {users["Website"]} \nUsername : {users["Username"]} \nPassword : {password}\n\n')

def delete_user(website):
    js=load_file()
    new_js=list()
    for users in js:
        if users["Website"]!=website:
            new_js.append(users)
    save(new_js)

if __name__=="__main__":
    if sys.argv[1]=="add":
        if len(sys.argv)<5:
            print("Missing arguments")
        add_new(sys.argv[2],sys.argv[3],sys.argv[4])
    elif sys.argv[1]=="delete":
        if len(sys.argv)<3:
            print("Website name required")
        delete_user(sys.argv[2])
    elif sys.argv[1]=="list_all":
        list_all()
    elif sys.argv[1]=="show":
        if len(sys.argv)<3:
            print("Website name required")
        list_user(sys.argv[2])
    else:
        print("Invalid argument")