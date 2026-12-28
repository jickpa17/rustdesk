"""Prepare an unsigned, x64, attended-support MSIX candidate. No signing/publishing."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET

from PIL import Image

F = "http://schemas.microsoft.com/appx/manifest/foundation/windows10"
U = "http://schemas.microsoft.com/appx/manifest/uap/windows10"
R = "http://schemas.microsoft.com/appx/manifest/foundation/windows10/restrictedcapabilities"
ET.register_namespace("", F)
ET.register_namespace("uap", U)
ET.register_namespace("rescap", R)
PILOT = ("TECHITO.Soporte.Pilot", "CN=TECHITO Test Pilot", "TECHITO")
FORBIDDEN = {".sys", ".inf", ".cat", ".msi", ".msix", ".appx", ".pfx", ".pem", ".key"}
FORBIDDEN_DIR = {"drivers", "usbmmidd_v2"}
ASSETS = {"StoreLogo.png": (50, 50), "Square44x44Logo.png": (44, 44),
          "Square150x150Logo.png": (150, 150)}


def identity_from_env(env):
    values = tuple(env.get(key, "").strip() for key in
                   ("PACKAGE_IDENTITY", "PACKAGE_PUBLISHER", "PACKAGE_DISPLAY"))
    if any(values) and not all(values):
        raise ValueError("Provide all three Partner Center identity fields or leave all empty.")
    name, publisher, display = values if all(values) else PILOT
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.-]{2,49}", name):
        raise ValueError("Invalid Package Identity Name.")
    if not publisher.startswith("CN=") or any(ord(c) < 32 for c in publisher + display):
        raise ValueError("Invalid publisher identity/display name.")
    version = env.get("PACKAGE_VERSION", "").strip() or "1.5.4.0"
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+\.0", version):
        raise ValueError("MSIX version must use four numbers, last number zero.")
    numbers = list(map(int, version.split(".")))
    if not 1 <= numbers[0] <= 65535 or any(n > 65535 for n in numbers):
        raise ValueError("MSIX version outside allowed range.")
    return name, publisher, display, ".".join(map(str, numbers)), not any(values)


def manifest(identity):
    name, publisher, display, version, _ = identity
    p = ET.Element(f"{{{F}}}Package", {"IgnorableNamespaces": "uap rescap"})
    def child(parent, tag, text=None, **attrs):
        node = ET.SubElement(parent, tag, attrs)
        if text is not None:
            node.text = text
        return node
    child(p, f"{{{F}}}Identity", Name=name, Publisher=publisher,
          Version=version, ProcessorArchitecture="x64")
    props = child(p, f"{{{F}}}Properties")
    child(props, f"{{{F}}}DisplayName", "TECHITO Soporte")
    child(props, f"{{{F}}}PublisherDisplayName", display)
    child(props, f"{{{F}}}Logo", "Assets\\StoreLogo.png")
    deps = child(p, f"{{{F}}}Dependencies")
    child(deps, f"{{{F}}}TargetDeviceFamily", Name="Windows.Desktop",
          MinVersion="10.0.19041.0", MaxVersionTested="10.0.26100.0")
    res = child(p, f"{{{F}}}Resources")
    child(res, f"{{{F}}}Resource", Language="es-CO")
    apps = child(p, f"{{{F}}}Applications")
    app = child(apps, f"{{{F}}}Application", Id="TechitoSoporte",
                Executable="rustdesk.exe", EntryPoint="Windows.FullTrustApplication")
    child(app, f"{{{U}}}VisualElements", DisplayName="TECHITO Soporte",
          Description="Asistencia remota con autorización del cliente",
          BackgroundColor="#FFFFFF", Square44x44Logo="Assets\\Square44x44Logo.png",
          Square150x150Logo="Assets\\Square150x150Logo.png")
    caps = child(p, f"{{{F}}}Capabilities")
    child(caps, f"{{{R}}}Capability", Name="runFullTrust")
    return ET.ElementTree(p)


def prepare(source, logo, target, identity):
    if target.exists():
        raise ValueError("Target directory must not exist.")
    if not (source / "rustdesk.exe").is_file() or not (source / "data" / "flutter_assets").is_dir():
        raise ValueError("Expected unpacked Flutter Windows Release output.")
    for f in source.rglob("*"):
        rel = f.relative_to(source)
        if f.is_symlink() or f.suffix.lower() in FORBIDDEN or any(
                part.lower() in FORBIDDEN_DIR for part in rel.parts):
            raise ValueError(f"Unexpected driver, installer, credential or symlink: {rel}")
    shutil.copytree(source, target)
    assets = target / "Assets"
    assets.mkdir()
    with Image.open(logo) as img:
        image = img.convert("RGBA")
        bounds = image.getbbox()
        if not bounds:
            raise ValueError("Empty logo.")
        image = image.crop(bounds)
        for filename, size in ASSETS.items():
            icon = image.copy()
            icon.thumbnail((int(size[0]*.86), int(size[1]*.86)), Image.Resampling.LANCZOS)
            canvas = Image.new("RGBA", size, (255, 255, 255, 255))
            canvas.alpha_composite(icon, ((size[0]-icon.width)//2, (size[1]-icon.height)//2))
            canvas.convert("RGB").save(assets / filename)
    manifest(identity).write(target / "AppxManifest.xml", encoding="utf-8", xml_declaration=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--logo", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--makeappx", type=Path, required=True)
    args = p.parse_args()
    identity = identity_from_env(os.environ)
    args.output.mkdir(parents=True, exist_ok=False)
    output = args.output.resolve()
    with tempfile.TemporaryDirectory(prefix="techito-msix-") as tmp:
        stage = Path(tmp) / "package"
        prepare(args.source, args.logo, stage, identity)
        package = output / ("TECHITO-Soporte-MSIX-piloto-sin-firma.msix" if identity[-1]
                            else "TECHITO-Soporte-MSIX-candidato-sin-firma.msix")
        subprocess.run([str(args.makeappx), "pack", "/d", str(stage), "/p", str(package), "/o"], check=True)
        if not package.is_file() or package.stat().st_size == 0:
            raise RuntimeError("MakeAppx returned no package.")
        (output / "AppxManifest.xml").write_bytes((stage / "AppxManifest.xml").read_bytes())
        with package.open("rb") as fh:
            sha = hashlib.file_digest(fh, "sha256").hexdigest()
        (output / "SHA256SUMS.txt").write_text(f"{sha}  {package.name}\n", encoding="ascii")
        (output / "LEEME.txt").write_text(
            "Candidato no firmado. No distribuir ni publicar.\n"
            "Requiere pruebas en Windows aislado, identidad oficial y certificacion Store.\n"
            "Sin servicios ni controladores incluidos por este empaquetado.\n"
            "Fuentes AGPL-3.0: https://github.com/jickpa17/rustdesk/tree/"
            + os.environ.get("GITHUB_SHA", "feat/techito-microsoft-store-pilot") + "\n",
            encoding="utf-8")


if __name__ == "__main__":
    main()
