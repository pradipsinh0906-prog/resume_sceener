import pdfplumber
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

def extract_text(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text


def get_score(job_desc, resume_text):
    emb1 = model.encode(job_desc)
    emb2 = model.encode(resume_text)
    return cosine_similarity([emb1], [emb2])[0][0]