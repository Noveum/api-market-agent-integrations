"""Build the API.market OpenAI plugin ZIP. Requires only Python 3."""

import argparse
import json
import os
from pathlib import Path
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent


def build(output):
    manifest = json.loads((ROOT / "plugin.json").read_text())
    extension = manifest["extensions"]["com.openai"]
    skills = {path.relative_to(ROOT) for path in (ROOT / "skills").glob("*/SKILL.md")}
    onboarding = Path(extension["onboardingSkill"])
    if onboarding not in skills:
        raise ValueError("The onboarding skill must be included in the package")

    files = {Path("plugin.json"), Path("mcp.json"), *skills}
    for field in ("logo", "composerIcon"):
        asset = Path(extension["interface"][field])
        if asset.is_absolute() or ".." in asset.parts or asset.parts[:1] != ("assets",):
            raise ValueError(f"Expected a local asset for {field}")
        files.add(asset)

    if output.suffix != ".zip":
        raise ValueError("Choose an output path ending in .zip")
    with tempfile.NamedTemporaryFile(dir=output.parent, delete=False) as tmp:
        temporary = Path(tmp.name)
    try:
        with ZipFile(temporary, "w", compression=ZIP_DEFLATED) as archive:
            for source in sorted(files):
                data = (ROOT / source).read_bytes()
                entry = ZipInfo(source.as_posix(), (1980, 1, 1, 0, 0, 0))
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                archive.writestr(
                    entry, data, compress_type=ZIP_DEFLATED, compresslevel=9
                )
        os.replace(temporary, output)
    finally:
        temporary.unlink(missing_ok=True)
    print(f"Built {manifest['name']} {manifest['version']} at {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    build(parser.parse_args().output)
