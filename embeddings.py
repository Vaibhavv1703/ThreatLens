from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")


# sentences = [
#     "A vulnerability exists in the Linux kernel.",
#     "The Linux kernel contains a security flaw.",
#     "I enjoy playing cricket."
# ]

# embeddings = model.encode(sentences)
# print(embeddings)
# print(embeddings.shape)

# similarity = cos_sim(embeddings[0], embeddings[1])
# print(similarity)

# similarity = cos_sim(embeddings[0], embeddings[2])
# print(similarity)

def chunk_text(text, chunk_size, overlap):
    words = text.split()
    chunks = []

    for i in range(0, len(words), chunk_size - overlap):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)

    return chunks

def retrieve(query, chunks, embeddings, k=3):
    if(k <= 0):
        raise ValueError("Invalid value of k. k = ", k)
    query_embedding = model.encode(query)
    
    similarities = cos_sim(query_embedding, embeddings)
    similarities = similarities.cpu().numpy().flatten()

    best_match_index = np.argsort(similarities)[::-1][:k]
    best_chunks = []
    for idx in best_match_index:
        best_chunks.append(chunks[idx])

    return best_chunks



para = "A security vulnerability was discovered in the authentication module of a web application. The vulnerability allows attackers to bypass authentication by sending specially crafted HTTP requests. This occurs because the application does not properly validate session tokens before granting access to protected resources. An attacker could exploit this flaw to access sensitive user information and perform unauthorized actions. Developers have released a security patch that fixes the session validation issue. Users are advised to update their applications to the latest version to prevent potential exploitation."

chunks = chunk_text(text=para, chunk_size=20, overlap=5)
print(chunks)

embeddings = model.encode(chunks)
print(embeddings)
print(embeddings.shape)

query = "How can an attacker bypass authentication?"
query_embedding = model.encode(query)

similarities = cos_sim(query_embedding, embeddings)
print(similarities)

# best_match_index = similarities.argmax()
# print(best_match_index)
# print(chunks[best_match_index])

similarities = similarities.cpu().numpy().flatten()
best_match_index = np.argsort(similarities)[::-1][:3]
best_chunks = []
for idx in best_match_index:
    best_chunks.append(chunks[idx])

print(best_chunks)