# Hotel Intelligence Lab
Build a small hotel search and content portfolio over 12 weeks. Start with a working offline baseline, then replace one piece at a time. All properties, translations and relevance labels are fictional teaching examples.

## First 15 minutes
Extract the ZIP. Open the folder containing this README in VS Code. In a terminal with Python 3.10+ run the following from that folder. On Windows you can substitute `py` for `python`. No installation, network, GPU or API key is required.

```sh
python -m unittest discover -s tests -v
python -m src.lab all
python -m src.lab search A
```

Open [the data guide](data/README.md) and compare A with B and C. Predict which will rank first if location is the only feature. Change [the weights](configs/weights.json) to [1,0,0,0], run search again, then restore [0.30,0.25,0.25,0.20]. Explain the change in [your experiment log](experiments/log.md).

## Weekly workflow
Use [the 12-week checklist](PLAN.md) to open each lesson. Budget 2 hours for reading, 4 for implementation and 2 for evaluation and notes. The offline tasks are the core path. Optional model work requires separate packages and model weights. The starter contains no trained models.

1. Read the relevant spec and predict a result before coding.
2. Save the current output using `python -m src.lab all > reports/baseline.txt`.
3. Change one component and add a test. Run the suite again.
4. Record evidence and a limitation before ticking the box.

## Project map
- [Architecture](docs/architecture.md) and [model experiments](docs/models.md)
- [FAQ](specs/faq-generation/README.md), [translation](specs/translation/README.md), [similarity](specs/hotel-similarity/README.md), [ranking](specs/ranking/README.md)
- [Python entry point](src/lab.py), [tests](tests/test_lab.py), [notebook prompts](notebooks/README.md)
- [Final portfolio report](reports/README.md) and [coding agent guidance](AGENTS.md)

Keep company data and credentials out of this project. Publish only examples you have permission to share.
