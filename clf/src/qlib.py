"""Q(diff, type, question, options, explanation, k=1)
diff: "E" easy | "M" medium | "MH" medium-hard | "H" hard
The first k options are correct; they are shuffled at build time."""
BANK = []
_c = [None]; _s = [None]
def chapter(n): _c[0] = n
def session(n): _s[0] = n
def Q(diff, qtype, question, options, explanation, k=1):
    assert diff in ("E", "M", "MH", "H"), diff
    assert qtype in ("scenario", "direct", "calculation", "tricky")
    assert len(options) >= 4 and 1 <= k < len(options)
    assert len(set(options)) == len(options), question
    assert (k == 2) == ("Select TWO" in question), question
    BANK.append(dict(chapter=_c[0], session=_s[0], difficulty=diff, type=qtype,
                     question=question, options=options, k=k, explanation=explanation))
