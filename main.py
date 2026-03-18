from fastapi import FastAPI

app = FastAPI(title="Word Counter API")


@app.get("/")
def home():
    return {"message": "Word Counter API is running!"}


@app.get("/wordcount/{text}")
def count_words(text: str):
    words = text.split()
    word_freq = {}
    for word in words:
        word = word.lower()
        word_freq[word] = word_freq.get(word, 0) + 1
    return {
        "original_text": text,
        "total_words": len(words),
        "unique_words": len(word_freq),
        "word_frequency": word_freq,
    }