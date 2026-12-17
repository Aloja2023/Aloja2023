# CRM analytics classroom demonstration

This standalone teaching example illustrates company matching and follow-up tracking using fictional records. It was written separately from the production application. It contains no production code, original Git history, sponsor records or credentials.

## Run locally

Use Python 3.9 or newer. No installation of dependencies or network access is needed.

```sh
python3 demo.py
python3 -m unittest -v
```

Order 101 matches one company. Order 102 goes to manual review, leaving a matched total of 40.00. Submissions 5 through 10 have no follow-up recorded. A missing log alone cannot prove nobody contacted the customer.

The matching rule ignores capitalization and punctuation. Ambiguous names go to review. Repeated order IDs stop the calculation so totals cannot be inflated. The six tests include three follow-up cases modeled on the Week 12 exercise.
