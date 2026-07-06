import json

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_community.embeddings import HuggingFaceEmbeddings

# -----------------------------
# Load Product Data
# -----------------------------

with open("products.json", "r", encoding="utf-8") as file:
    products = json.load(file)

with open("product_knowledge.json", "r", encoding="utf-8") as file:
    knowledge = json.load(file)

print("Products Loaded Successfully!")
print("Knowledge Base Loaded Successfully!")

# -----------------------------
# Merge Product + AI Knowledge
# -----------------------------

documents = []

for product in products:

    extra = next(
        (item for item in knowledge if item["id"] == product["id"]),
        None
    )

    content = f"""
Product Name: {product['name']}
Category: {product['category']}
Price: {product['price']}
Description: {product['description']}

AI Description:
{extra['ai_description'] if extra else ''}

Keywords:
{', '.join(extra['keywords']) if extra else ''}

Use Cases:
{', '.join(extra['use_cases']) if extra else ''}
"""

    documents.append(
        Document(
            page_content=content,
            metadata={
                "id": product["id"],
                "name": product["name"]
            }
        )
    )

print("Documents Created:", len(documents))

# -----------------------------
# Load Embedding Model
# -----------------------------

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Embedding Model Loaded!")

# -----------------------------
# Build LangChain FAISS
# -----------------------------

vectorstore = FAISS.from_documents(
    documents,
    embedding
)

print("LangChain FAISS Created Successfully!")

# -----------------------------
# Test Search
# -----------------------------

query = "Laptop for Python programming"

results = vectorstore.similarity_search(query, k=3)

print("\nTop AI Results\n")

for item in results:

    print("--------------------------------")

    print(item.metadata["name"])

    print(item.page_content[:250])

    print()