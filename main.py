# The GPS Has No Idea Where You Are
# One deadpan line in the GPS's own voice, for a lost driver.
# Revision: the GPS stays confident and the situation is absurd, instead of the machine admitting surprise.
# The fence has no gate, and never had one: the machine is sure, the driver is lost.
import os

TEXT = "You have arrived. Your destination is on the other side of this fence. There is no gate. There was never a gate."
LIMIT = 200

def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry text is {len(text)} chars, over limit {LIMIT}"
    return text

def main():
    text = entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
