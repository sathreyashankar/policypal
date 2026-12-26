from rag import to_numbers

question = to_numbers("How do I claim my travel costs?", "query")
print("How many numbers:", len(question))

for text in [
    "Upload your bills within three weeks of returning.",
    "Park bicycles in the basement.",
]:
    piece = to_numbers(text, "document")
    print(round(float(question @ piece), 2), text)