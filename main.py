import os

# Get output directory from environment or default to /output
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

# Our description of the internet in one word (revised pick: Cookie)
# Why it wins over 'Tab': It captures the universal, petty annoyance of every website
# demanding your consent before you can read a single sentence.
word = "Cookie"

file_path = os.path.join(output_dir, "entry.txt")
with open(file_path, "w", encoding="utf-8") as f:
    f.write(word)
