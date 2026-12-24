"""Probe (21 November 2026): the one-definition contribution recursion, walked from a prose witness sheet.

The engine is not changed. It runs the trace as it does today. The sheet is a
piece of prose outside the trace, and the table of "what on the sheet each
answer used" is the reader's own note (here: Claude's readings), kept beside
the record. Scratch wording, written only to exercise the engine; not entry text.

Usage: py -3 sheet_walk_probe.py <VDfirst checkout with the braces rework (PR 8)>
"""
import sys
from fractions import Fraction

sys.path.insert(0, sys.argv[1])

from demand import Demand, InjectProvenance, Trace  # noqa: E402
from engine import VDInstance  # noqa: E402
from prediction_set import build_prediction_set  # noqa: E402
from simulator import Simulator  # noqa: E402

ENTRIES = [
    ("net-force_p", "haze_p plus contribution_p_n where n is 0"),
    ("contribution_p_n",
     "if length_p exceeds n then impressed-force_p_n plus contribution_p_m where m is the number after n, "
     "otherwise the zero vector"),
    ("haze_p", "whatever acts on p that the account leaves out"),
    ("length_p", "the number of interactions acting on p"),
    ("impressed-force_p_n", "what interaction number n impresses on p"),
]

# The sheet for A, as first written. Prose; the line numbers are only for citing it in the note.
SHEET_A = [
    "A is a small steel block.",
    "A hangs from a light string tied to a hook in the ceiling.",
    "The string pulls up on A with 10 N.",
    "A is in a lab at the Earth's surface. The Earth pulls down on A with 98/5 N.",
    "A's mass is 2 kg.",
    "Take up as positive.",
    "Ignore the air.",
]
# A line a second look at the scene adds later (variants B and C).
LATE_LINE = "A thread tied under A pulls down on A with 3 N."


def show(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator} N" if value.denominator != 1 else f"{value.numerator} N"


def run(length_answers, forces, haze=Fraction(0)):
    """Walk the recursion. length_answers[n] is what the reader answers for the length at level n."""
    instance = VDInstance("one-definition scratch")
    instance.append_many(ENTRIES)
    sim = Simulator(instance)
    trace = Trace.start(sim, "net-force_A")

    def apply(node, pos):
        call = node.headword_at(pos)
        index = sim.entry_indexes(call)[0]
        trace.expand_node(sim, node, pos, index, f"E{index} for {call}")
        return node.children()[pos]

    def value(node, pos, text):
        call = node.headword_at(pos)
        index = sim.entry_indexes(call)[0]
        trace.expand_node(sim, node, pos, index, f"a value for {call}", replacement=text)

    def next_call(node, pos, text):
        child = Demand(sim.analyse(text), provenance=InjectProvenance(text))
        trace.inject_node(node, pos, child, text, "the counter is set")
        return apply(child, 0)

    top = apply(trace.root, 0)
    value(top, 0, show(haze))
    levels = [next_call(top, 1, "contribution_A_0")]
    n = 0
    while True:
        level = levels[-1]
        length = length_answers[n]
        value(level, 0, str(length))
        if length > n:
            value(level, 1, show(forces[n]))
            levels.append(next_call(level, 2, f"contribution_A_{n + 1}"))
            n += 1
        else:
            trace.flatten_node(level, [1, 2], "the member and the tail are not asked for")
            trace.reduce_node(level, "the zero vector", f"{length} does not exceed {n}")
            break
    running = Fraction(0)
    for k in reversed(range(len(levels) - 1)):
        running += forces[k]
        trace.reduce_node(levels[k], show(running), "the adding branch, then the sum")
    trace.reduce_node(top, show(haze + running), "haze plus the contribution")
    trace.issue("net force on A")
    return build_prediction_set(trace)


WALLS = ("whatever acts on", "the number of interactions", "what interaction number")


def print_walk(title, result, notes):
    print(f"\n== {title}")
    print("result:", result.issued[-1].result, "| steps:", len(result.predictions),
          "| every step recorded:", result.dependency_selection_complete)
    wall = 0
    for claim in result.predictions:
        stimulus, response = claim.evidence.stimulus, claim.evidence.response
        if claim.kind == "meaning_preservation" and stimulus.startswith(WALLS):
            note = notes[wall] if wall < len(notes) else ""
            wall += 1
            print(f"  wall {wall} ({claim.id}): {stimulus!r} -> {response!r}\n        used: {note}")
    print("  same wording, answers given:")
    seen = {}
    for claim in result.predictions:
        if claim.kind == "meaning_preservation" and claim.evidence.stimulus.startswith(WALLS):
            seen.setdefault(claim.evidence.stimulus, []).append((claim.id, claim.evidence.response))
    for stimulus, answers in seen.items():
        if len(answers) > 1:
            print(f"    {stimulus!r}: " + ", ".join(f"{i} {a!r}" for i, a in answers))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print("Sheet for A, as first written:")
    for number, line in enumerate(SHEET_A, 1):
        print(f"  {number}. {line}")
    print(f"Line added later in variants B and C:\n  8. {LATE_LINE}")

    string, earth, thread = Fraction(10), Fraction(-98, 5), Fraction(-3)

    notes_a = [
        "line 7 only, and it is an instruction, not testimony; 'the account' is not on the sheet",
        "lines 3 and 4 counted; lines 1, 2, 5, 6, 7 read and not counted; nothing else on the sheet (the whole sheet)",
        "line 3 for the size, line 6 for the sign; that number 0 is the string is on no paper",
        "the whole sheet again",
        "line 4 for the size, line 6 for the sign; that number 1 is the Earth needs what was chosen at wall 3",
        "the whole sheet again",
    ]
    print_walk("A. The sheet as first written (7 lines) for the whole trace",
               run([2, 2, 2], [string, earth]), notes_a)

    notes_b = [
        "line 7, as in A",
        "the 7-line sheet: lines 3 and 4",
        "line 3, line 6",
        "the 8-line sheet: lines 3, 4 and 8",
        "line 4, line 6",
        "the 8-line sheet",
        "line 8, line 6; that number 2 is the thread is on no paper",
        "the 8-line sheet",
    ]
    print_walk("B. Line 8 is added after wall 3; the reader answers each wall from the sheet as it then stands",
               run([2, 3, 3, 3], [string, earth, thread]), notes_b)

    result_b2 = run([2, 2, 3, 3], [string, earth, thread])
    print("\n== B2. Line 8 is added after wall 5 (one level later than in B)")
    print("result:", result_b2.issued[-1].result, "| steps:", len(result_b2.predictions))
    print("  length answers:", ", ".join(
        f"{c.id} {c.evidence.response!r}" for c in result_b2.predictions
        if c.kind == "meaning_preservation" and c.evidence.stimulus.startswith("the number of interactions")))

    print("\n== C. Line 8 is added after the last wall; the trace is the same record as A")
    print("  Re-reading each of A's six answers against the final 8-line sheet (Claude's readings):")
    for wall, verdict in enumerate([
        "haze '0 N': the sheet still cannot say; if the thread is not a member, the answer should be '-3 N'",
        "length '2': the final sheet gives 3 -> looks like a misreading, though it was right when made",
        "member 0 '10 N': still right",
        "length '2': the final sheet gives 3 -> looks like a misreading",
        "member 1 '-98/5 N': still right",
        "length '2': the final sheet gives 3 -> looks like a misreading",
    ], 1):
        print(f"    wall {wall}: {verdict}")
