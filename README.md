# ai-agent-assurance

Independent open-source v0.1 prototype.

Evaluate recorded agent events for tool allowlists, human approval, reported untrusted-instruction handling and outcome verification. This is an offline trace checker, not a live agent monitor or an independent hallucination or prompt-injection detector. Event labels must come from trusted evidence; omitted events cannot be detected.

## Run locally

Requires Python 3.10+.

```sh
git clone https://github.com/divysrivastava-code/ai-agent-assurance.git
cd ai-agent-assurance
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Load or edit the bundled synthetic JSON sample in the dashboard, evaluate and download findings.

## Tests

```sh
python -m unittest discover -s tests -v
```

See [methodology](docs/methodology.md) and [sample](examples/sample.json). No paid AI API required. Contributions welcome. Never submit confidential employer or client data.

MIT license.
