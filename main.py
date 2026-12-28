"""Generates text from word-pair probabilities."""
import random

def generate(text, length, seed=1):
    words = text.split()
    chain = {}
    for a, b in zip(words, words[1:]):
        chain.setdefault(a, []).append(b)
    rng = random.Random(seed)
    out = [words[0]]
    while len(out) < length and out[-1] in chain:
        out.append(rng.choice(chain[out[-1]]))
    return " ".join(out)


if __name__ == "__main__":
    text = "the cat sat on the mat and the dog sat on the rug and the cat ran"
    print(generate(text, 12))
