# realitycheck-ai

Independent open-source v0.1 prototype.

Structures user-supplied claims, evidence, assumptions and resource constraints. Returns conservative decision gates without arbitrary numerical confidence scores. Does not autonomously research or verify claims, and is not professional advice.

## Run locally

Python 3.10+ recommended.

```sh
git clone https://github.com/divysrivastava-code/realitycheck-ai.git
cd realitycheck-ai
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Edit the bundled synthetic example, evaluate and download results. No paid AI API required for this prototype.

## Tests

```sh
python -m unittest discover -s tests -v
```

See [product roadmap](docs/roadmap.md) and [example](examples/sample.json). Contributions welcome. Use authorised data only. MIT license.
