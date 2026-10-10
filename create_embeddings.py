import json
import os
import numpy as np
from sentence_transformers import SentenceTransformer


# ============================================================
# PATHS
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_PATH = os.path.join(
    BASE_DIR,
    "datasets",
    "arxiv_clean_50000.json"
)

EMBEDDING_DIR = os.path.join(
    BASE_DIR,
    "embeddings"
)

EMBEDDING_FILE = os.path.join(
    EMBEDDING_DIR,
    "arxiv_embeddings.npy"
)

METADATA_FILE = os.path.join(
    EMBEDDING_DIR,
    "arxiv_metadata.json"
)


# ============================================================
# SETTINGS
# ============================================================

BATCH_SIZE = 64

MODEL_NAME = "all-MiniLM-L6-v2"


# ============================================================
# CREATE EMBEDDING DIRECTORY
# ============================================================

os.makedirs(
    EMBEDDING_DIR,
    exist_ok=True
)


# ============================================================
# CHECK DATASET
# ============================================================

if not os.path.exists(DATASET_PATH):

    print("ERROR: Dataset not found!")

    print()
    print("Expected file:")
    print(DATASET_PATH)

    raise SystemExit


# ============================================================
# LOAD MODEL
# ============================================================

print("=" * 60)
print("InnovationOS - Research Paper Embedding Generator")
print("=" * 60)

print()
print("Loading SentenceTransformer model...")
print()

model = SentenceTransformer(
    MODEL_NAME
)

print("Model loaded successfully.")
print()


# ============================================================
# LOAD DATASET
# ============================================================

print("Loading research-paper dataset...")

with open(
    DATASET_PATH,
    "r",
    encoding="utf-8"
) as file:

    papers = json.load(file)


print(
    f"Total papers loaded: {len(papers):,}"
)

print()


# ============================================================
# PREPARE TEXT
# ============================================================

texts = []
metadata = []


print("Preparing paper text...")


for paper in papers:

    title = paper.get(
        "title",
        ""
    ).strip()

    abstract = paper.get(
        "abstract",
        ""
    ).strip()

    categories = paper.get(
        "categories",
        ""
    ).strip()

    # Combine title + abstract
    text = (
        title
        + ". "
        + abstract
    )

    texts.append(text)

    metadata.append({
        "id": paper.get("id", ""),
        "title": title,
        "categories": categories
    })


print(
    f"Prepared {len(texts):,} papers."
)

print()


# ============================================================
# GENERATE EMBEDDINGS
# ============================================================

print("=" * 60)
print("Generating embeddings...")
print("=" * 60)

print()

print(
    f"Batch size: {BATCH_SIZE}"
)

print(
    "Please wait. This may take some time."
)

print()


embeddings = model.encode(
    texts,
    batch_size=BATCH_SIZE,
    show_progress_bar=True,
    convert_to_numpy=True,
    normalize_embeddings=True
)


# ============================================================
# CONVERT TO FLOAT32
# ============================================================

embeddings = embeddings.astype(
    np.float32
)


# ============================================================
# SAVE EMBEDDINGS
# ============================================================

print()
print("Saving embeddings...")

np.save(
    EMBEDDING_FILE,
    embeddings
)


# ============================================================
# SAVE METADATA
# ============================================================

print("Saving paper metadata...")

with open(
    METADATA_FILE,
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        metadata,
        file,
        ensure_ascii=False,
        indent=2
    )


# ============================================================
# FINAL INFORMATION
# ============================================================

print()
print("=" * 60)
print("EMBEDDING GENERATION COMPLETED")
print("=" * 60)

print()

print(
    f"Papers processed : {len(papers):,}"
)

print(
    f"Embedding shape  : {embeddings.shape}"
)

print()

print("Embedding file:")
print(EMBEDDING_FILE)

print()

print("Metadata file:")
print(METADATA_FILE)

print()

print("=" * 60)
print("DONE")
print("=" * 60)