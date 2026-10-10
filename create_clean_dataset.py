import json
import random

# ============================================================
# FILE PATHS
# ============================================================

INPUT_FILE = r"C:\Users\rames\Desktop\innovationOS\datasets\arxiv_ai_papers.json"

OUTPUT_FILE = r"C:\Users\rames\Desktop\innovationOS\datasets\arxiv_clean_50000.json"

MAX_PAPERS = 50000

random.seed(42)


# ============================================================
# STRICT AI / ML CATEGORIES
# ============================================================

RELEVANT_CATEGORIES = {
    "cs.AI",
    "cs.LG",
    "cs.CL",
    "cs.CV",
    "cs.RO",
    "cs.NE",
    "stat.ML"
}


# ============================================================
# VARIABLES
# ============================================================

selected_papers = []
eligible_count = 0


# ============================================================
# START
# ============================================================

print("=" * 60)
print("InnovationOS - Clean Research Dataset Creation")
print("=" * 60)
print()

print("Input dataset:")
print(INPUT_FILE)

print()
print("Reading existing 1 GB dataset...")
print("Please wait. Do NOT close the terminal.")

print()


# ============================================================
# READ EXISTING DATASET
# ============================================================

with open(INPUT_FILE, "r", encoding="utf-8") as infile:

    for line in infile:

        line = line.strip()

        # Skip brackets
        if line == "[" or line == "]" or not line:
            continue

        # Remove comma after JSON object
        if line.endswith(","):
            line = line[:-1]

        try:
            paper = json.loads(line)

        except json.JSONDecodeError:
            continue

        categories = paper.get("categories", "")

        categories_list = categories.split()

        # ----------------------------------------------------
        # Keep only strict AI/ML categories
        # ----------------------------------------------------

        category_match = any(
            category in RELEVANT_CATEGORIES
            for category in categories_list
        )

        if not category_match:
            continue

        eligible_count += 1

        # ----------------------------------------------------
        # Reservoir sampling
        # ----------------------------------------------------

        if len(selected_papers) < MAX_PAPERS:

            selected_papers.append(paper)

        else:

            random_index = random.randint(
                0,
                eligible_count - 1
            )

            if random_index < MAX_PAPERS:

                selected_papers[random_index] = paper

        # ----------------------------------------------------
        # Progress
        # ----------------------------------------------------

        if eligible_count % 100000 == 0:

            print(
                f"Eligible papers processed: "
                f"{eligible_count:,}"
            )


# ============================================================
# SAVE DATASET
# ============================================================

with open(
    OUTPUT_FILE,
    "w",
    encoding="utf-8"
) as outfile:

    json.dump(
        selected_papers,
        outfile,
        ensure_ascii=False,
        indent=2
    )


# ============================================================
# FINAL RESULT
# ============================================================

print()
print("=" * 60)
print("CLEAN DATASET CREATED")
print("=" * 60)

print()

print(
    f"Eligible papers found : "
    f"{eligible_count:,}"
)

print(
    f"Papers selected       : "
    f"{len(selected_papers):,}"
)

print()

print("Output file:")
print(OUTPUT_FILE)

print()

print("=" * 60)
print("DONE")
print("=" * 60)