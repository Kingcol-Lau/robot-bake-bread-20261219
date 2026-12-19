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
    # Gate: whole JPEG/PNG, at most 1 MiB. Verify before copying so a
    # truncated or oversized picture fails here, not at judging.
    src_path = os.path.join(here, "entry.jpg")
    size = os.path.getsize(src_path)
    assert 0 < size <= 1024 * 1024, size
    with open(src_path, "rb") as probe:
        assert probe.read(2) == b"\xff\xd8", "entry.jpg is not a JPEG"
    dst = os.path.join(out_dir, "entry.png")
    # Atomic publish: copy to a temp name, verify the byte count, then
    # rename, so a partial picture is never the judged entry.
    tmp = dst + ".tmp"
    with open(src_path, "rb") as src, open(tmp, "wb") as out:
        shutil.copyfileobj(src, out)
    assert os.path.getsize(tmp) == size
    os.chmod(tmp, 0o644)
    os.replace(tmp, dst)


if __name__ == "__main__":
    main()
