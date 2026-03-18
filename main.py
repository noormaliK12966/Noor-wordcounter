from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Noor's Word Counter API")


class TextInput(BaseModel):
    text: str


@app.get("/")
def home():
    return {"message": "Noor's Word Counter API is running!"}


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


@app.post("/wordcount")
def count_words_post(input: TextInput):
    words = input.text.split()
    word_freq = {}
    for word in words:
        word = word.lower()
        word_freq[word] = word_freq.get(word, 0) + 1
    return {
        "original_text": input.text,
        "total_words": len(words),
        "unique_words": len(word_freq),
        "word_frequency": word_freq,
    }


@app.patch("/wordcount/update")
def update_text(input: TextInput):
    cleaned = input.text.strip().lower()
    words = cleaned.split()
    return {
        "original_text": input.text,
        "cleaned_text": cleaned,
        "total_words": len(words),
    }


@app.delete("/wordcount/delete")
def delete_text():
    return {"message": "Text has been cleared successfully!"}