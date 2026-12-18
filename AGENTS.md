# Working on llm-prompt-engineering

Compare extraction F1 separately from relevance MAE and rank correlation. Generate both reports with python -m prompt_eval --output-dir results.

## Local checks

After the README setup, run from the repository root.

```sh
python -m unittest discover -s tests -p test_prompt_eval.py
```

The [verification workflow](.github/workflows/CI.yml) retains `results/report.json` for seven days after a successful run. Report skipped integration checks separately.
