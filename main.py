import sys
import os
import json
passwords_file="main.json"
def load_file():
    with open(passwords_file) as file:
        return json.load(file)
def save(new_json):
    with open(passwords_file , "r") as file:
        json.dump(new_json,file,indent=4)
