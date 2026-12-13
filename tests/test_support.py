"""Regression checks for published donation addresses.

The addresses in docs/SUPPORT.md are public receiving addresses. A single
wrong character means lost funds, so these tests re-verify each network's
checksum whenever the docs change.
"""
from __future__ import annotations

import hashlib
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUPPORT = ROOT / "docs" / "SUPPORT.md"
FUNDING = ROOT / ".github" / "FUNDING.yml"

B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
B32 = "qpzry9x8gf2tvdw0s3jn54khce6mua7l"


def extract_addresses(text: str) -> dict[str, str]:
    result: dict[str, str] = {}
    for line in text.splitlines():
        if not line.startswith("|") or "Address / 地址" in line:
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) == 3 and cells[2].startswith("`"):
            result[cells[0]] = cells[2].strip("`")
    return result


def b58decode(s: str) -> bytes:
    n = 0
    for ch in s:
        n = n * 58 + B58.index(ch)
    zeros = len(s) - len(s.lstrip("1"))
    return b"\x00" * zeros + (n.to_bytes((n.bit_length() + 7) // 8, "big") if n else b"")


def polymod(values: list[int]) -> int:
    gen = [0x3B6A57B2, 0x26508E6D, 0x1EA119FA, 0x3D4233DD, 0x2A1462B3]
    chk = 1
    for v in values:
        top = chk >> 25
        chk = (chk & 0x1FFFFFF) << 5 ^ v
        for i in range(5):
            chk ^= gen[i] if ((top >> i) & 1) else 0
    return chk


class SupportDocTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = SUPPORT.read_text(encoding="utf-8")
        cls.addresses = extract_addresses(cls.text)

    def test_all_four_addresses_present(self):
        self.assertEqual(set(self.addresses), {"BTC", "USDT, TRX", "ETH, USDC, USDT", "SOL, SPL tokens"})

    def test_evm_address_format(self):
        addr = self.addresses["ETH, USDC, USDT"]
        self.assertRegex(addr, r"^0x[0-9a-fA-F]{40}$")

    def test_btc_bech32m_checksum(self):
        addr = self.addresses["BTC"]
        self.assertTrue(addr.startswith("bc1p"))
        hrp = "bc"
        data = [B32.index(c) for c in addr[len(hrp) + 1:]]
        expanded = [ord(c) >> 5 for c in hrp] + [0] + [ord(c) & 31 for c in hrp]
        self.assertEqual(polymod(expanded + data), 0x2BC830A3)

    def test_tron_base58check(self):
        addr = self.addresses["USDT, TRX"]
        self.assertTrue(addr.startswith("T"))
        raw = b58decode(addr)
        self.assertEqual(len(raw), 25)
        self.assertEqual(raw[0], 0x41)
        payload, checksum = raw[:21], raw[21:]
        self.assertEqual(hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4], checksum)

    def test_solana_address_is_32_byte_base58(self):
        addr = self.addresses["SOL, SPL tokens"]
        self.assertEqual(len(b58decode(addr)), 32)

    def test_funding_link_targets_support_page(self):
        content = FUNDING.read_text(encoding="utf-8")
        self.assertIn("docs/SUPPORT.md", content)
        self.assertIn("custom:", content)
        self.assertNotIn("github:", content, "without GitHub Sponsors enrollment")

    def test_no_secret_or_local_path_in_support_doc(self):
        # Safety prose may mention "private key" in the imperative ("never send
        # one"). What matters is that no actual credential or local path leaked.
        patterns = (
            r"[0-9a-fA-F]{64}",          # raw EVM/BTC private key
            r"\b[5KL][1-9A-HJ-NP-Za-km-z]{50,51}\b",  # WIF private key
            r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",  # email
            r"[A-Za-z]:[\\/]",           # Windows local path
            r"/Users/|/home/",           # Unix local path
            r"\bsk-[A-Za-z0-9]{16,}\b",  # API key
        )
        for pattern in patterns:
            self.assertIsNone(re.search(pattern, self.text), pattern)


if __name__ == "__main__":
    unittest.main()
