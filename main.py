"""Write the group chat name to /output/entry.txt (stdlib only, deterministic)."""

import os

# Kept over stock AI gags ("Skynet", "Robot Overlords", "AI Judges You"):
# a typing indicator is a group-chat-native joke — it makes the judge feel
# like a participant already mid-reply, not a distant machine, and the
# ellipsis leaves the verdict hanging, which is the whole premise.
TEXT = "the judge is typing\u2026"


def main() -> None:
    # Competition gate: the name must be 1-140 chars; fail loudly instead of
    # writing an empty or over-long entry.
    text = TEXT.strip()
    if not text:
        raise ValueError("group chat name must not be empty")
    if len(text) > 140:
        raise ValueError(f"group chat name is {len(text)} chars, over the 140-char limit")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
