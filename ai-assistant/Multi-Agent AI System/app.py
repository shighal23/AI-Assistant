def researcher():
    return "AI is future"

def writer(text):
    return f"Article: {text}"

def reviewer(text):
    return f"Improved: {text}"

def multi_agent():

    data = researcher()
    draft = writer(data)
    final = reviewer(draft)

    return final

print(multi_agent())