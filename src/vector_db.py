from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings

def load_vector_db():

    texts = [
        "Diabetes is a chronic disease affecting blood sugar.",
        "Hypertension is high blood pressure.",
        "Asthma causes breathing difficulty.",
        "Migraine causes severe headache."
    ]

    embeddings = OpenAIEmbeddings()

    db = Chroma.from_texts(texts, embeddings)

    return db