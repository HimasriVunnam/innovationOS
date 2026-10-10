import json
import os
import re

# ============================================================
# FILE PATHS
# ============================================================

INPUT_FILE = r"C:\Users\rames\Downloads\archive\arxiv-metadata-oai-snapshot.json"

OUTPUT_FILE = r"C:\Users\rames\Desktop\innovationOS\datasets\arxiv_ai_papers.json"


# ============================================================
# RELEVANT ARXIV CATEGORIES
# ============================================================

RELEVANT_CATEGORIES = {
    "cs.AI",      # Artificial Intelligence
    "cs.LG",      # Machine Learning
    "cs.CL",      # Natural Language Processing
    "cs.CV",      # Computer Vision
    "cs.RO",      # Robotics
    "cs.NE",      # Neural and Evolutionary Computing
    "cs.IR",      # Information Retrieval
    "cs.HC",      # Human-Computer Interaction
    "cs.MA",      # Multi-Agent Systems
    "stat.ML"     # Machine Learning
}


# ============================================================
# RELEVANT KEYWORDS
# ============================================================

KEYWORDS = [
    "artificial intelligence",
    "machine learning",
    "deep learning",
    "neural network",
    "neural networks",
    "natural language processing",
    "computer vision",
    "robotics",
    "generative ai",
    "generative artificial intelligence",
    "large language model",
    "large language models",
    "llm",
    "llms",
    "transformer",
    "transformers",
    "foundation model",
    "foundation models",
    "reinforcement learning",
    "speech recognition",
    "image classification",
    "object detection",
    "data science",
    "recommendation system",
    "recommendation systems",
    "knowledge graph",
    "retrieval augmented generation",
    "retrieval-augmented generation",
    "multimodal",
    "autonomous system",
    "autonomous systems",
    "autonomous vehicle",
    "autonomous vehicles"
]


# ============================================================
# KEYWORD MATCHING FUNCTION
# ============================================================

def contains_keyword(text):
    """
    Checks keywords using word boundaries so that
    'ai' does not match unrelated words.
    """

    text = text.lower()

    for keyword in KEYWORDS:

        # Escape special characters
        escaped_keyword = re.escape(keyword)

        # Word-boundary matching
        pattern = r"\b" + escaped_keyword + r"\b"

        if re.search(pattern, text):
            return True

    return False


# ============================================================
# CREATE OUTPUT DIRECTORY
# ============================================================

os.makedirs(
    os.path.dirname(OUTPUT_FILE),
    exist_ok=True
)


# ============================================================
# COUNTERS
# ============================================================

total_papers = 0
selected_papers = 0


# ============================================================
# START PROCESSING
# ============================================================

print("=" * 60)
print("InnovationOS - Improved arXiv Dataset Extraction")
print("=" * 60)
print()
print("Input:")
print(INPUT_FILE)
print()
print("Output:")
print(OUTPUT_FILE)
print()
print("Processing started...")
print("Please do NOT close this window.")
print()


# ============================================================
# READ DATASET LINE BY LINE
# ============================================================

with open(
    INPUT_FILE,
    "r",
    encoding="utf-8"
) as infile, open(
    OUTPUT_FILE,
    "w",
    encoding="utf-8"
) as outfile:

    outfile.write("[\n")

    first_record = True

    for line in infile:

        line = line.strip()

        if not line:
            continue

        # ----------------------------------------------------
        # Parse JSON
        # ----------------------------------------------------

        try:
            paper = json.loads(line)

        except json.JSONDecodeError:
            continue

        total_papers += 1

        # ----------------------------------------------------
        # Get paper fields
        # ----------------------------------------------------

        paper_id = paper.get("id", "")
        title = paper.get("title", "")
        abstract = paper.get("abstract", "")
        categories = paper.get("categories", "")

        categories_list = categories.split()

        # ----------------------------------------------------
        # Category filtering
        # ----------------------------------------------------

        category_match = any(
            category in RELEVANT_CATEGORIES
            for category in categories_list
        )

        # ----------------------------------------------------
        # Keyword filtering
        # ----------------------------------------------------

        combined_text = (
            title + " " + abstract
        )

        keyword_match = contains_keyword(combined_text)

        # ----------------------------------------------------
        # Select paper
        # ----------------------------------------------------

        if category_match or keyword_match:

            selected_papers += 1

            selected_data = {
                "id": paper_id,
                "title": title.strip(),
                "abstract": abstract.strip(),
                "categories": categories
            }

            if not first_record:
                outfile.write(",\n")

            json.dump(
                selected_data,
                outfile,
                ensure_ascii=False
            )

            first_record = False

        # ----------------------------------------------------
        # Progress
        # ----------------------------------------------------

        if total_papers % 100000 == 0:

            print(
                f"Processed: {total_papers:,} | "
                f"Selected: {selected_papers:,}"
            )

    outfile.write("\n]\n")


# ============================================================
# COMPLETION
# ============================================================

print()
print("=" * 60)
print("PROCESSING COMPLETED")
print("=" * 60)
print()
print(f"Total papers processed : {total_papers:,}")
print(f"Relevant papers found  : {selected_papers:,}")
print()
print("Output:")
print(OUTPUT_FILE)
print()
print("=" * 60)