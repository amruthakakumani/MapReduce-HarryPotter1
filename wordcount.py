

from mrjob.job import MRJob
import re

WORD_RE = re.compile(r"[A-Za-z']+")

class MRWordCount(MRJob):
    def mapper(self, _, line):
        # map: emit (lowercased_word, 1) for each token
        for w in WORD_RE.findall(line):
            yield w.lower(), 1

    def reducer(self, word, counts):
        # reduce: sum counts
        yield word, sum(counts)

if __name__ == "__main__":
    MRWordCount.run()
