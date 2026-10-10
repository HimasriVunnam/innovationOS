
async function analyzeIdea() {
    const title = document.getElementById("title").value.trim();
    const description = document.getElementById("description").value.trim();

    const button = document.getElementById("analyzeButton");
    const loading = document.getElementById("loading");
    const errorMessage = document.getElementById("errorMessage");
    const resultPlaceholder = document.getElementById("resultPlaceholder");
    const results = document.getElementById("results");

    errorMessage.textContent = "";

    if (!title || !description) {
        errorMessage.textContent =
            "Please enter both the idea title and description.";
        return;
    }

    button.disabled = true;
    button.textContent = "Analyzing...";
    loading.style.display = "block";

    try {
        // Connect to the working FastAPI backend on port 8001
        const response = await fetch(
            "http://127.0.0.1:8001/analyze",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    title: title,
                    description: description
                })
            }
        );

        if (!response.ok) {
            throw new Error("Server error: " + response.status);
        }

        const data = await response.json();

        // Display the results section
        resultPlaceholder.classList.add("hidden");
        results.classList.remove("hidden");

        // Display the submitted idea
        document.getElementById("resultTitle").textContent =
            data.idea_title || title;

        // Read the actual scores returned by the backend
        const novelty = Number(data.novelty_score ?? 0);
        const similarity = Number(
            data.research_similarity_score ?? 0
        );

        // Display the research match verdict
        document.getElementById("verdict").textContent =
            data.research_match_level || "Analysis completed";

        // Display the actual novelty score
        document.getElementById("noveltyScore").textContent =
            novelty.toFixed(2) + "%";

        // Display the research similarity score
        document.getElementById("similarityScore").textContent =
            similarity.toFixed(2) + "%";

        // Display the most similar research paper
        const papers = data.top_3_research_papers || [];

        const similarTitle =
            document.getElementById("similarTitle");

        const similarDescription =
            document.getElementById("similarDescription");

        const similarScore =
            document.getElementById("similarScore");

        if (papers.length > 0) {
            similarTitle.textContent = papers[0].title;

            similarDescription.textContent =
                "Research paper ID: " + papers[0].id +
                " | Category: " + papers[0].categories;

            similarScore.textContent =
                "Research similarity: " +
                Number(papers[0].similarity_score).toFixed(2) + "%";
        } else {
            similarTitle.textContent = "No matching papers found";
            similarDescription.textContent = "";
            similarScore.textContent = "";
        }

        // Display the top 3 research papers
        const topIdeasList =
            document.getElementById("topIdeasList");

        topIdeasList.innerHTML = "";

        papers.forEach((paper, index) => {
            const div = document.createElement("div");
            div.className = "top-idea-item";

            const heading = document.createElement("strong");
            heading.textContent =
                (index + 1) + ". " + paper.title;

            const score = document.createElement("p");
            score.textContent =
                "Research similarity: " +
                Number(paper.similarity_score).toFixed(2) + "%";

            const category = document.createElement("p");
            category.textContent =
                "Category: " + paper.categories;

            div.appendChild(heading);
            div.appendChild(score);
            div.appendChild(category);

            topIdeasList.appendChild(div);
        });

    } catch (error) {
        console.error("InnovationOS error:", error);

        errorMessage.textContent =
            "Unable to analyze the idea. Make sure the FastAPI backend is running on port 8001. Error: " +
            error.message;

    } finally {
        button.disabled = false;
        button.textContent = "Analyze Innovation";
        loading.style.display = "none";
    }
}