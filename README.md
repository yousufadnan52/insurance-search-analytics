# Insurance search analytics

This analysis checks 2,652 sections from 341 insurance pages for missing content and repeated URLs. It helps identify where a search could return several results that all lead to the same page.

[Explore the dashboard](https://yousufadnan52.github.io/Deep-Learning-based-Recommendation-Engine/) · [Read the SQL](analysis/pages.sql) · [Original model notebook](archive/Model.ipynb)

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

Open [docs/index.html](docs/index.html) locally in a browser. Both scripts use the Python standard library. The first loads the [source CSV](archive/preprocess_dataset.csv) into SQLite, trims whitespace and groups sections by exact URL. The second embeds the results in a standalone HTML file. GitHub Pages serves the docs directory.

## Project history

Our team built the original search engine with Sentence Transformers and FAISS. I added the SQL analysis and interactive dashboard. The [archive](archive/) contains the original notebooks and partial application files. Some paths depend on the original environment.
