import os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from huffman import *


class TestHuffman(unittest.TestCase):
    def roundtrip(self, text):
        blob, *_ = compress_bytes(text)
        self.assertEqual(decompress_bytes(blob), text)

    def test_normal(self):      self.roundtrip("this is an example of a huffman tree")
    def test_empty(self):       self.roundtrip("")
    def test_single_char(self): self.roundtrip("aaaaaaaa")
    def test_one_letter(self):  self.roundtrip("a")
    def test_unicode(self):     self.roundtrip("नमस्ते दुनिया 😀 hello")
    def test_newlines(self):    self.roundtrip("line1\nline2\r\n\ttabbed")

    def test_prefix_free(self):
        codes = generate_codes(build_tree(build_frequency("abracadabra")))
        for a in codes:
            for b in codes:
                if a != b:
                    self.assertFalse(codes[b].startswith(codes[a]))

    def test_frequent_char_shorter_code(self):
        codes = generate_codes(build_tree(build_frequency("aaaaaaaabbbc")))
        self.assertLessEqual(len(codes["a"]), len(codes["c"]))

    def test_compression_actually_smaller(self):
        text = "hello world " * 500
        blob, *_ = compress_bytes(text)
        self.assertLess(len(blob), len(text.encode()))

    def test_file_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            src, mid, out = (os.path.join(d, x) for x in ("a.txt", "a.huf", "b.txt"))
            with open(src, "w", encoding="utf-8") as f: f.write("file test " * 100)
            compress_file(src, mid); decompress_file(mid, out)
            with open(src, encoding="utf-8") as a, open(out, encoding="utf-8") as b:
                self.assertEqual(a.read(), b.read())

    def test_bad_file(self):
        with self.assertRaises(ValueError): decompress_bytes(b"XXXXrandom")


if __name__ == "__main__":
    unittest.main()
