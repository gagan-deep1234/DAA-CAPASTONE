# File Compression Using Huffman Coding

**Subject:** Design and Analysis of Algorithms (DAA) - Capstone Project 3
**Student:** Prashant Kanwal | B.Tech CSE (AIML), Section G | Roll No. 2501730468

## Problem Statement
Build a lossless text-file compression system using Huffman Coding that calculates character frequencies,
constructs a Huffman Tree, generates binary codes, performs encoding and decoding, analyses time/space
complexity and compares original vs compressed file sizes.

## Algorithm (Greedy)
1. **Frequency table** - count every character in the file.
2. **Min-heap** - every character becomes a leaf node keyed by its frequency.
3. **Build tree** - pop the 2 smallest nodes, merge into a parent (freq = sum), push back; repeat until one node is left.
4. **Generate codes** - walk root to leaf: left = `0`, right = `1`.
5. **Encode** - replace each character by its code and pack bits into bytes.
6. **Decode** - rebuild the same tree from the stored frequency table and follow bits from the root; on reaching a leaf output the character and restart from the root.

Frequent characters get **short** codes, rare characters get **long** codes. The code is **prefix-free**
(no code is the start of another), so decoding is unambiguous.

## Complexity
| Phase | Time | Space |
|---|---|---|
| Frequency count | O(n) | O(k) |
| Build tree (min-heap) | O(k log k) | O(k) |
| Generate codes | O(k) | O(k) |
| Encode | O(n) | O(n) output |
| Decode | O(n) | O(k) |
| **Overall** | **O(n + k log k)** | **O(k)** (+ output) |

n = number of characters, k = number of distinct characters (k is small, so the overall cost is effectively O(n)).

## Project Structure
```
huffman.py        core algorithm (Node, tree, codes, encode/decode, file format)
main.py           command line interface
analysis.py       size comparison, entropy, benchmark and graph
tests/            11 unit tests (empty file, single char, unicode, prefix-free ...)
samples/          sample.txt, sample_large.txt
benchmark.png     time/size graph
VIVA_NOTES.md     viva questions and answers
```

## How to Run
Requires Python 3.8+ (no libraries needed; matplotlib only for the graph).
```bash
python main.py demo                                   # step-by-step demo with tree
python main.py compress samples/sample_large.txt out.huf
python main.py decompress out.huf restored.txt
python main.py analyze samples/sample_large.txt       # code table + comparison
python main.py benchmark                              # time vs input size + graph
python -m unittest discover -s tests -v               # run tests
```

## Results
| File | Original | Compressed | Space saved |
|---|---|---|---|
| samples/sample.txt | 1094 B | 981 B | 10.33 % |
| samples/sample_large.txt | 27350 B | 15363 B | 43.83 % |

* Huffman average code length **4.382 bits/char** vs theoretical minimum (entropy) **4.352 bits/char** vs fixed 8 bits/char.
* Decompressed file is byte-for-byte identical to the original (lossless).
* Very small files save less because the stored frequency table (header) is a fixed overhead.
* Benchmark: frequency + encode time grows linearly with n, tree-building time stays almost constant (depends only on k).

![benchmark](benchmark.png)

## Limitations
* Works on text files (UTF-8). Binary files are not supported.
* Header stores the full frequency table; canonical Huffman codes could shrink it further.
* Huffman is optimal among symbol-by-symbol codes but does not exploit repeated phrases (unlike LZ77/ZIP).
