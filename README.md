# Prompt engineering evaluation

Compare structured job entity extraction and topic relevance scoring using versioned prompts.

## Offline prompt evaluation

Run the synthetic replay with Python 3.12 and no dependencies or credentials.

```shell
python -m prompt_eval --output-dir results
python -m unittest discover -s tests -p test_prompt_eval.py
```

The versioned templates adapt labeled examples from
`notebooks/job_descriptin_entity_extraction.ipynb` and topic relevance scoring
from `notebooks/web_score.ipynb`. Prompts show one input/output example before
the case to score. The provider callback accepts a prompt and returns JSON
text. Replay uses fixed synthetic responses and exercises strict validation
and bounded correction retries without network access.

Extraction reports exact label and span precision, recall, and F1, both
overall and per entity type. Relevance reports absolute error and Spearman
rank correlation. The sample deliberately includes a malformed first response
and extraction errors so the checks exercise more than a perfect case. These
outputs describe a small fixture, and live model quality requires a separate
run on independently labeled data.

The older notebooks and Flask scaffold are historical experiments. The supported demo is the offline CLI above.
