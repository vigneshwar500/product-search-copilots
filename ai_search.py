import json
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_community.embeddings import HuggingFaceEmbeddings

# Load products
with open("products.json", "r", encoding="utf-8") as f:
    products = json.load(f)

# Load AI knowledge
with open("product_knowledge.json", "r", encoding="utf-8") as f:
    knowledge = json.load(f)

documents = []

for product in products:

    extra = next((k for k in knowledge if k["id"] == product["id"]), None)

    text = f"""
    Product Name: {product['name']}
    Category: {product['category']}
    Price: {product['price']}
    Description: {product['description']}

    AI Description:
    {extra['ai_description'] if extra else ""}

    Keywords:
    {", ".join(extra['keywords']) if extra else ""}

    Use Cases:
    {", ".join(extra['use_cases']) if extra else ""}
    """

    documents.append(
        Document(
            page_content=text,
            metadata=product
        )
    )

# Load embedding model
embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Build FAISS Vector Store
vectorstore = FAISS.from_documents(documents, embedding)


def ai_search(query):
    """
    Returns matching products using AI semantic search.
    """

    results = vectorstore.similarity_search(query, k=5)

    output = []

    for result in results:
        output.append(result.metadata)

    return output
if __name__ == "__main__":

    results = ai_search("laptop for gaming")

    print(results)