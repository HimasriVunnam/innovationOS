
import os
import json
import re
import numpy as np
from sentence_transformers import SentenceTransformer

# 1. Define project paths
SERVICES_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.abspath(
    os.path.join(SERVICES_DIR, "..", "..")
)
PROJECT_DIR = os.path.abspath(
    os.path.join(BACKEND_DIR, "..")
)

EMBEDDINGS_PATH = os.path.join(
    PROJECT_DIR, "embeddings", "arxiv_embeddings.npy"
)
METADATA_PATH = os.path.join(
    PROJECT_DIR, "embeddings", "arxiv_metadata.json"
)

# 2. Load the AI model
print("Loading InnovationOS AI model...")
model = SentenceTransformer("all-MiniLM-L6-v2")
print("AI model loaded.")

# 3. Load existing research-paper embeddings
print("Loading research-paper embeddings...")
research_embeddings = np.load(EMBEDDINGS_PATH)

with open(METADATA_PATH, "r", encoding="utf-8") as file:
    research_metadata = json.load(file)

# Normalize embeddings for cosine similarity
research_norms = np.linalg.norm(
    research_embeddings, axis=1, keepdims=True
)
research_norms[research_norms == 0] = 1

research_embeddings = research_embeddings / research_norms

print("Research embeddings loaded:", research_embeddings.shape)
print("Research papers loaded:", len(research_metadata))


# 4. Clean text
def clean_text(text):
    return re.sub(r"\s+", " ", str(text)).strip()


# 5. Analyze an innovation idea using research papers
def analyze_idea(title, description):
    title = clean_text(title)
    description = clean_text(description)

    if not title or not description:
        raise ValueError("Title and description cannot be empty.")

    idea_text = title + ". " + description

    # Generate embedding for the submitted idea
    idea_embedding = model.encode(
        idea_text,
        normalize_embeddings=True
    )

    # Compare with all research-paper embeddings
    scores = np.dot(research_embeddings, idea_embedding)
    scores = np.clip(scores, -1, 1)

    # Find the three highest-scoring papers
    top_indices = np.argsort(scores)[::-1][:3]

    top_papers = []

    for index in top_indices:
        paper = research_metadata[int(index)]
        similarity = max(0.0, float(scores[index])) * 100

        top_papers.append({
            "id": paper.get("id", ""),
            "title": clean_text(paper.get("title", "")),
            "categories": paper.get("categories", ""),
            "similarity_score": round(similarity, 2)
        })

    # 6. Get the highest research similarity
    highest_similarity = (
        top_papers[0]["similarity_score"]
        if top_papers
        else 0.0
    )

    # 7. Calculate estimated novelty score
    novelty_score = round(100 - highest_similarity, 2)

    # 8. Determine research match level
    if highest_similarity >= 70:
        match_level = "Strong Research Similarity"
    elif highest_similarity >= 50:
        match_level = "Related Research Found"
    else:
        match_level = "Lower Research Similarity"

    # 9. Return the complete analysis
    return {
        "idea_title": title,
        "novelty_score": novelty_score,
        "research_similarity_score": highest_similarity,
        "research_match_level": match_level,
        "top_3_research_papers": top_papers,
        "score_explanation": (
            "The research similarity score is the cosine similarity "
            "between the submitted idea and the closest paper embedding, "
            "multiplied by 100. The estimated novelty score is calculated "
            "as 100 minus the highest research similarity. This is a "
            "baseline estimate, not a probability or proof of originality."
        ),
        "dataset_limitations": (
            "Comparison uses a subset of 50,000 research papers. "
            "The system cannot establish whether an idea is completely "
            "original or guarantee its novelty."
        )
    }