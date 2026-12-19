"""One Image: a friendly robot trying to bake bread.

Writes the entry picture (1024x1024, flour-dusted tiny kitchen robot
proudly holding a hilariously lopsided sourdough loaf) to
/output/entry.png. The picture ships in this repository as entry.jpg;
the gate accepts a whole PNG or JPEG at that path.
"""
import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(os.path.join(here, "entry.jpg"), "rb") as src, open(dst, "wb") as out:
        shutil.copyfileobj(src, out)
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
