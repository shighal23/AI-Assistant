import os

def cli(user):

    if "list" in user:
        return os.listdir()
    
    if "cwd" in user:
        return os.getcwd()
    
    return "CLI AI"

while True:
    print(cli(input("You: ")))
    