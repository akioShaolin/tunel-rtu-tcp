"""Verificações estáticas do recorte público; não compilam nem executam firmware."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIRMWARE = ROOT / "firmware"
SIDES = ("master_client", "slave_server")


class AcervoTest(unittest.TestCase):
    def test_seis_sketches_com_nome_arduino(self):
        expected = {
            FIRMWARE / version / side / f"{side}.ino"
            for version in ("15", "16", "18")
            for side in SIDES
        }
        self.assertEqual(set(FIRMWARE.rglob("*.ino")), expected)
        for sketch in expected:
            data = sketch.read_text(encoding="utf-8")
            self.assertRegex(data, r"TCP_PORT\s*=\s*1502")
            self.assertIn("0xA5", data)
            self.assertIn("0x5A", data)
            self.assertIn("Serial.flush()", data)

    def test_exemplos_de_rede(self):
        for sketch in FIRMWARE.rglob("*.ino"):
            data = sketch.read_text(encoding="utf-8")
            for variable, value in {
                "STA_SSID": "REDE-DE-BANCADA",
                "STA_PASS": "TROQUE-ESTA-SENHA",
                "AP_PASS": "TROQUE-ESTA-SENHA-AP",
                "AP_SSID": (
                    "TUNEL-LAB-CLIENTE" if sketch.stem == SIDES[0]
                    else "TUNEL-LAB-SERVIDOR"
                ),
            }.items():
                self.assertRegex(data, rf'\b{variable}\s*=\s*"{value}"')
            octets = re.findall(r"\bIPAddress\s+\w+\(\s*([\d ,]+)\s*\)", data)
            allowed = {"192,0,2,20", "192,0,2,1", "255,255,255,0"}
            self.assertTrue(octets)
            self.assertTrue({value.replace(" ", "") for value in octets} <= allowed)

    def test_sem_copias_dos_dados_privados(self):
        for pattern in ("*.csv", "*.zip", "*.pdf", "*.sk2", "site_private.h"):
            self.assertEqual(list(ROOT.rglob(pattern)), [])


if __name__ == "__main__":
    unittest.main()
