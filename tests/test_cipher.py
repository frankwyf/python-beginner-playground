import unittest

from beginner_playground.cipher import caesar_cipher, extended_vigenere


class TestCipher(unittest.TestCase):
    def test_caesar_round_trip(self):
        text = "Hello World :)"
        encrypted = caesar_cipher(text, key=3)
        decrypted = caesar_cipher(encrypted, key=3, decrypt=True)
        self.assertEqual(decrypted, text)

    def test_vigenere_round_trip(self):
        text = "run a beginner project"
        key = "python"
        encrypted = extended_vigenere(text, key)
        decrypted = extended_vigenere(encrypted, key, decrypt=True)
        self.assertEqual(decrypted, text)


if __name__ == "__main__":
    unittest.main()
