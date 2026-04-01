from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import google.generativeai as genai

# 🔑 Gemini setup
genai.configure(api_key="AIzaSyBB46GV7Lw3OgbiZMHyP6BEy-49BYqoh68")
model = genai.GenerativeModel("gemini-2.5-flash")

# Global vectorizer
vectorizer = TfidfVectorizer()

# 1. Chunking
def chunk_text(text, chunk_size=500):
    words = text.split()
    return [" ".join(words[i:i+chunk_size]) for i in range(0, len(words), chunk_size)]

# 2. Build index (instead of FAISS)
def build_index(chunks):
    return vectorizer.fit_transform(chunks)

# 3. Retrieve relevant chunks
def retrieve(query, index, chunks, k=3):
    q_vec = vectorizer.transform([query])
    sims = cosine_similarity(q_vec, index)[0]
    
    top_k = sims.argsort()[-k:][::-1]
    return [chunks[i] for i in top_k]

# 4. Gemini reviewer
def review_paper(context):
    prompt = f"""
You are a strict academic reviewer.

Analyze the paper and give:
- Clarity issues
- Methodology issues
- Missing components
- Suggestions

Paper:
{context}
"""
    response = model.generate_content(prompt)
    return response.text