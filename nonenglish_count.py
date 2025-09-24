
from mrjob.job import MRJob
import re
from spellchecker import SpellChecker

WORD_RE = re.compile(r"[A-Za-z']+")
spell = SpellChecker()  # English dictionary

def is_non_english(token):
    t = token.lower()
    # basic filters: alphabetic-ish, length>=3
    if len(t) < 3:
        return False
    if not re.fullmatch(r"[A-Za-z']+", token):
        return False
    # known misspellings / names / spells likely not in dictionary → counted
    # spell.correction(t) returns best guess; if t is unknown, it stays unknown
    return t not in spell and spell.correction(t) != t

class MRNonEnglishCount(MRJob):
    def mapper(self, _, line):
        for w in WORD_RE.findall(line):
            if is_non_english(w):
                yield w.lower(), 1

    def reducer(self, token, counts):
        yield token, sum(counts)

if __name__ == "__main__":
    MRNonEnglishCount.run()
