def search(query):
    return f"Result for {query}"

def summarize(text):
    return f"Summary: {text}"

def research(query):

    data = search(query)
    return summarize(data)

print(research("AI"))