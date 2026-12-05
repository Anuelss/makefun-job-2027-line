import os
import sys

LINE = "By 2027 my job is reading the rejection email from the model that replaced me — written by the model that replaced me."


def main():
    if not (1 <= len(LINE) <= 140):
        print(f"error: line must be 1-140 chars, got {len(LINE)}", file=sys.stderr)
        sys.exit(1)
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        sys.exit(1)
    if not LINE.strip():
        print("error: line must not be only whitespace", file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    out_path = out_dir if out_dir.endswith(".txt") else os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Read-back verification: confirm the written bytes are exactly
    # the line plus a single trailing newline.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != (LINE + "\n").encode("utf-8"):
        print(f"error: read-back mismatch in {out_path}", file=sys.stderr)
        sys.exit(1)

    print(f"wrote {out_path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
