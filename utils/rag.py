documents = []

def add_document(text):
    chunks = [text[i:i+500] for i in range(0, len(text), 500)]
    for chunk in chunks:
        documents.append(chunk)

def retrieve(query):
    results = []
    for doc in documents:
        if query.lower() in doc.lower():
            results.append(doc)
    return results[:3]