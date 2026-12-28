import tempfile
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET
from PIL import Image
from techito_msix import identity_from_env, manifest, prepare, F, R, ASSETS

class MsixTests(unittest.TestCase):
    def test_pilot_identity(self):
        self.assertTrue(identity_from_env({})[-1])

    def test_partner_identity_is_exact_and_xml_safe(self):
        values = {"PACKAGE_IDENTITY": "12345TECHITO.Soporte", "PACKAGE_PUBLISHER": 'CN=Example & Co',
                  "PACKAGE_DISPLAY": "TECHITO & Co", "PACKAGE_VERSION": "1.5.5.0"}
        ident = identity_from_env(values)
        root = ET.fromstring(ET.tostring(manifest(ident).getroot()))
        self.assertEqual(root.find(f"{{{F}}}Identity").get("Publisher"), values["PACKAGE_PUBLISHER"])
        self.assertFalse(ident[-1])
        self.assertEqual(root.find(f".//{{{R}}}Capability").get("Name"), "runFullTrust")

    def test_reject_partial_identity_and_invalid_version(self):
        for env in [{"PACKAGE_IDENTITY": "TECHITO.App"}, {"PACKAGE_VERSION": "1.5.4.1"},
                    {"PACKAGE_VERSION": "65536.0.0.0"}]:
            with self.assertRaises(ValueError):
                identity_from_env(env)

    def test_copy_manifest_assets_and_reject_driver(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            src = base / "release"
            (src / "data" / "flutter_assets").mkdir(parents=True)
            (src / "rustdesk.exe").write_bytes(b"fixture")
            logo = base / "logo.png"
            Image.new("RGBA", (128, 80), (0, 120, 255, 255)).save(logo)
            target = base / "stage"
            prepare(src, logo, target, identity_from_env({}))
            self.assertTrue((target / "AppxManifest.xml").is_file())
            self.assertEqual((target / "rustdesk.exe").read_bytes(), b"fixture")
            for name, size in ASSETS.items():
                with Image.open(target / "Assets" / name) as image:
                    self.assertEqual(image.size, size)
            (src / "unsafe.sys").write_bytes(b"fixture")
            with self.assertRaises(ValueError):
                prepare(src, logo, base / "rejected", identity_from_env({}))

if __name__ == "__main__":
    unittest.main()
