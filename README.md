# Insurance search analytics

How many different pages could a search return when it ranks individual sections? Our hackathon team built an insurance search prototype using Sentence Transformers and FAISS. I revisited the source data to examine how often sections share a page and where content is missing.

[Explore the dashboard](https://yousufadnan52.github.io/Deep-Learning-based-Recommendation-Engine/) · [Read the SQL](analysis/pages.sql) · [Original model notebook](hackathon/Model.ipynb)

## Findings

Of 341 source URLs, **335 contain multiple sections**. A search could return several passages from one page. To test whether grouping results helps, compare the number of distinct URLs in the first five results before and after keeping only the best passage per page. Check relevance separately with human judgments.

| Source data check | Count |
| --- | ---: |
| Sections | 2,652 |
| Blank headings | 8 |
| Blank bodies | 7 |
| Both blank | 5 |
| Sections missing either field | 10 |
| Pages affected | 8 |

The dashboard filters historical headings and URLs by keyword. Try “travel insurance” or select “Missing content” to inspect affected pages. The original semantic model runs separately from this static page.

## Reproduce the analysis

From the repository root with Python 3.9 or newer, run

```sh
python3 analysis/report.py
python3 analysis/build.py
```

Open [docs/index.html](docs/index.html) locally in a browser. Both scripts use the Python standard library. The first loads the [source CSV](hackathon/preprocess_dataset.csv) into SQLite, trims whitespace and groups sections by exact URL. The second embeds the results in a standalone HTML file. GitHub Pages serves the docs directory.

## Project history

The [hackathon folder](hackathon/) preserves the team's notebooks, screenshots, indexes and partial application files. The archived prototype is incomplete and may reference original local paths. The SQL review and dashboard are a later individual extension.
