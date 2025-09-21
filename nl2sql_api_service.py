# filename: app.py

from fastapi import FastAPI
from pydantic import BaseModel
from transformers import T5Tokenizer, T5ForConditionalGeneration
import torch

class NLQuery(BaseModel):
    query: str
    max_length: int = 128  # optional max length

model_name_or_path = "./nl2sql_t5_epoch3"  # path to your saved model
device = "cuda" if torch.cuda.is_available() else "cpu"

tokenizer = T5Tokenizer.from_pretrained(model_name_or_path)
model = T5ForConditionalGeneration.from_pretrained(model_name_or_path)
model.to(device)
model.eval()

app = FastAPI(title="NL2SQL API", description="Convert NL query to SQL using T5", version="1.0")

@app.post("/predict")
def predict(nl_query: NLQuery):
    query = nl_query.query
    max_len = nl_query.max_length

    input_ids = tokenizer(query, return_tensors="pt", truncation=True, max_length=max_len).input_ids.to(device)

    with torch.no_grad():
        generated_ids = model.generate(input_ids, max_length=max_len)

    sql_query = tokenizer.decode(generated_ids[0], skip_special_tokens=True)
    return {"nl_query": query, "sql_query": sql_query}

@app.get("/health")
def health():
    return {"status": "ok", "device": device}
