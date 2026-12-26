"""Run 'python test_build.py path/to/stock.bin' for offline release checks."""
from pathlib import Path
import struct
import sys
import zlib

from build_s23 import DELTA, S23, SIZE, digest, rebuild


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Supply the original FW.024 scaler image as the only argument.")
    stock = Path(sys.argv[1]).read_bytes()
    delta = DELTA.read_bytes()
    result = rebuild(stock, delta)
    if len(result) != SIZE or digest(result) != S23:
        raise RuntimeError("Unexpected output image")
    print("S23 output size and digest verified.")
    cases = (
        ("wrong size", stock[:-1], delta),
        ("modified input", bytes([stock[0] ^ 1]) + stock[1:], delta),
        ("bad header", stock, delta[1:]),
        ("truncated patch", stock, delta[:-1]),
        ("trailing data", stock, delta + b"x"),
        ("damaged patch", stock, delta[:-1] + bytes([delta[-1] ^ 1])),
    )
    for name, image, patch in cases:
        try:
            rebuild(image, patch)
        except (ValueError, zlib.error, struct.error):
            print("Rejected", name)
        else:
            raise RuntimeError("Accepted " + name)


if __name__ == "__main__":
    main()
