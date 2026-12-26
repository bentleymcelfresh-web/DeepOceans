"""Builds the mod, datapack and resource pack from src/ into dist/."""
import json, pathlib, shutil, zipfile

src = pathlib.Path("src")
dist = pathlib.Path("dist")
shutil.rmtree(dist, ignore_errors=True)
dist.mkdir()

# Stop the build if any JSON file has a typo.
for f in [*src.rglob("*.json"), *src.rglob("*.mcmeta")]:
    try:
        json.loads(f.read_text(encoding="utf-8"))
    except ValueError as e:
        raise SystemExit(f"Broken JSON in {f}: {e}")

version = json.loads((src / "fabric.mod.json").read_text())["version"]

def build(name, folders, extra):
    out = dist / name
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for folder in folders:
            for f in sorted((src / folder).rglob("*")):
                if f.is_file() and not f.name.startswith("."):
                    z.write(f, f.relative_to(src).as_posix())
        for source, target in extra:
            z.write(src / source, target)
    print("built", out)

build(f"DeepOceans-fabric-{version}.jar", ["data", "assets"], [("fabric.mod.json", "fabric.mod.json")])
build(f"DeepOceans-datapack-{version}.zip", ["data"], [("datapack.mcmeta", "pack.mcmeta")])
build(f"DeepOceans-resourcepack-{version}.zip", ["assets"], [("resourcepack.mcmeta", "pack.mcmeta")])
