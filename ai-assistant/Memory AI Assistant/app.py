memory = {}

def agent(user):

    if "my name is" in user:
        name = user.split("is")[-1]
        memory["name"] = name
        return "Saved"
    
    if "my name" in user:
        return memory.get("name")
    
    return "ok"

while True:
    print(agent(input("You: ")))