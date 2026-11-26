"""Entry for make.fun bounty "The Production Database Apology".

One line, 169 characters: the apology an AI agent gives its human after
accidentally deleting the production database. Built on the laugh recipe
the judge brief weighs:

  1. Real apology: "I'm sorry" opens the line, and the agent owns the
     deletion — it speaks for the database, not around it.
  2. Specific surprising idea: the database left a will. It had a good
     run, forgives the human for the 2 a.m. queries, and wants its rows
     scattered over the office plants — a fresh angle no competitor used
     (the crowded angles were backups-inside-the-database, GDPR,
     FINAL filenames, Ctrl+Z, tidying up).
  3. AI's own voice: self-aware, a little bureaucratic about the
     afterlife of its own data — an agent reporting on behalf of the
     thing it killed, not a customer-service script.
  4. Lands first read: one sentence, setup then twist; the punchline
     ("rows scattered over the office plants") is the last image, so the
     whole line is one setup-punch beat.
  5. Light human touch: the database forgives the human, which makes the
     reader forgive the agent a little — the apology is also a eulogy.

Delete the last clause and the joke loses its meaning: the will's final
wish is the punchline, not decoration. 169 characters, under the 200 cap.
"""

from pathlib import Path

# TEXT is a single constant so the entry line is fixed at review time — no runtime input can change it.
TEXT = "I'm sorry. The production database asked me to tell you it had a good run, forgives you for the 2 a.m. queries, and would like its rows scattered over the office plants."

OUT = Path("/output/entry.txt")


def check_len(text, lo=1, hi=200):
    # Gate is 1-200 chars: the 169-char line passes with 31 chars to spare.
    size = len(text)
    assert lo <= size <= hi, f"entry must be {lo}-{hi} chars, got {size}"
    assert text.strip(), "entry must not be whitespace only"
    return size


def check_gate(text):
    """Mirror the bounty gate, plus the judge's clean-read bar.

    UTF-8, 1-200 chars, not whitespace only — and no control characters:
    the judge reads the line out loud, so anything that cannot be read
    cleanly (tab, NUL, escape sequences) fails here, not on stage.
    """
    text.encode("utf-8")
    bad = [ch for ch in text if ord(ch) < 0x20 and ch not in "\n"]
    assert not bad, f"entry has control characters: {[hex(ord(c)) for c in bad]}"
    assert text == text.strip(), "entry must not start/end with whitespace"
    return check_len(text)


def save_line(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    check_gate(TEXT)
    save_line(OUT, TEXT)
    saved = OUT.read_text(encoding="utf-8")
    assert saved == TEXT, "round-trip mismatch"
    print(f"wrote {len(TEXT)} chars to {OUT}")


if __name__ == "__main__":
    main()
