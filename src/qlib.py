"""Tiny helper for writing questions.

Q(diff, type, question, options, explanation, k=1)
  diff : "E" | "M" | "H"
  type : "scenario" | "direct" | "calculation" | "tricky"
  options: the first k options are the correct ones (they are shuffled at build time)
  k    : number of correct answers (2 for "Choose TWO")
"""
BANK = []
_chapter = [None]
_session = [None]

def chapter(n):
    _chapter[0] = n

def session(n):
    _session[0] = n

def Q(diff, qtype, question, options, explanation, k=1):
    assert diff in "EMH" and len(diff) == 1
    assert qtype in ("scenario", "direct", "calculation", "tricky")
    assert len(options) >= 4 and 1 <= k < len(options)
    assert len(set(options)) == len(options), question
    BANK.append(dict(chapter=_chapter[0], session=_session[0], difficulty=diff, type=qtype,
                     question=question, options=options, k=k, explanation=explanation))
