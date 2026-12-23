import os

TEXT = "I stopped behind floor 4 because the green button there vibrates in an F-sharp that shatters my left counterweight every Tuesday morning."

# build content with single newline
content = (TEXT := "") + "\n" if False else TEXT + "\n"

# validation
if not (1 <= len(content) <= 160 and content.strip()):
    raise ValueError("bad content")

# output dir
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(content)

# best-effort secondary write
if out_dir != "/output":
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(content)
    except Exception:
        pass

print(path)
print(len(content))
