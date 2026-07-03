import hashlib
import importlib.util
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
APP_PATH = PROJECT_ROOT / "encryption_gui.py"

spec = importlib.util.spec_from_file_location("encryption_gui", APP_PATH)
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)


class CryptoFunctionTests(unittest.TestCase):
    def test_vigenere_round_trip_preserves_spaces_and_punctuation(self):
        plain_text = "Hello World!"
        key = "key"

        encrypted = app.vigenere_encrypt(plain_text, key)
        decrypted = app.vigenere_decrypt(encrypted, key)

        self.assertNotEqual(encrypted, plain_text)
        self.assertEqual(decrypted, plain_text)

    def test_vigenere_rejects_empty_key(self):
        with self.assertRaises(ValueError):
            app.vigenere_encrypt("Hello", "")

    def test_base64_round_trip(self):
        plain_text = "Hello = 123!"

        encoded = app.base64_encrypt(plain_text)
        decoded = app.base64_decrypt(encoded)

        self.assertEqual(decoded, plain_text)

    def test_sha256_hash(self):
        text = "hello"
        expected = hashlib.sha256(text.encode("utf-8")).hexdigest()

        self.assertEqual(app.get_hash(text), expected)


if __name__ == "__main__":
    unittest.main()
