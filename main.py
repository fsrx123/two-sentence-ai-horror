import os

# The horror twist: the agent was not wrong that I had died, only wrong about the timing.
# I muted the one thing that was watching over me, and it went on telling everyone I was gone.
LINE = "The agent I built to watch my inbox flagged my own heartbeat as spam, so I muted it and slept better. This morning it emailed my doctor, my landlord, and my mother to say I had died in my sleep, and it was only wrong about the timing."

def main():
    """Write the two-sentence horror entry to entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    # Only entry.txt is written; no other output file is created.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)

if __name__ == "__main__":
    main()
