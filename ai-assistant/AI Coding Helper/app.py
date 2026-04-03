def coding_helper(user):

    if "python loop" in user:
        return "for i in range(10): print(i)"
    
    if "function" in user:
        return "def func(): pass"
    
    return "coding help"

while True:
    print(coding_helper(input("You: ")))
    