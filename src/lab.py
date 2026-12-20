import argparse
import json
from pathlib import Path
from .faq import generate
from .translation import flags
from .ranking import rank
from .evaluation import ndcg


def read(path):
    return json.loads((Path(__file__).resolve().parents[1]/path).read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("task", choices=["faq","qa","search","eval","all"])
    parser.add_argument("hotel", nargs="?", default="A")
    args = parser.parse_args()
    hotels = read("data/hotels.json")
    index = {h[0]: h for h in hotels}
    weights = read("configs/weights.json")
    if args.hotel not in index:
        parser.error("Choose a hotel from A through F")
    if args.task in ("faq","all"):
        for h in hotels:
            print(h[0], generate(h))
    if args.task in ("qa","all"):
        for i, (source, candidate, reference) in enumerate(read("data/translations.json"), 1):
            print("Translation", i, flags(source,candidate) or "No rule triggered")
    if args.task in ("search","all"):
        print("ID score | location price amenities text")
        for key, score, parts in rank(index[args.hotel], hotels, weights):
            print(key, round(score,3), "|", *[round(x,3) for x in parts])
    if args.task in ("eval","all"):
        for key, labels in read("data/judgments.json").items():
            ids = [row[0] for row in rank(index[key], hotels, weights)]
            print(key, "NDCG@3", round(ndcg(ids, labels), 4))


if __name__ == "__main__":
    main()
