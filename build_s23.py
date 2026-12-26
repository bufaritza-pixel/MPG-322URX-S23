"""Recreate the S23 scaler image from a specific, unmodified MSI FW.024 image.

Python 3.9+. Uses local files only. No driver, device or network access.
"""
import argparse
import hashlib
from pathlib import Path
import struct
import zlib

SIZE = 56 * 65536
STOCK = 'd02b5abb341079d3e726a13e8b8ccf6cb2c39be46e1443c1d0e0a436ee9c1345'
S23 = '02bff46fad8a2abff81feafbe9ad08b9297b0f1868941131982e3e0112d00458'
NAME = 'MPG322URX_FW024_S23_02bff46f_F4CF.bin'
DELTA = Path(__file__).with_name('FW024-S23.delta')
MAGIC = b'322URX-S23\x00'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def rebuild(stock, patch):
    if len(stock) != SIZE or digest(stock) != STOCK:
        raise ValueError('Expected the original MPG 322URX QD-OLED FW.024 scaler .bin. Check the SHA-256.')
    if not patch.startswith(MAGIC):
        raise ValueError('Unknown patch header.')
    dec = zlib.decompressobj()
    changes = dec.decompress(patch[len(MAGIC):], SIZE + 1)
    if not dec.eof or dec.unused_data or dec.unconsumed_tail or len(changes) > SIZE:
        raise ValueError('Invalid or incomplete compressed data.')
    out = bytearray(stock)
    pos = end = 0
    while pos < len(changes):
        offset, count = struct.unpack_from('<II', changes, pos)
        pos += 8
        if not (end <= offset < offset + count <= SIZE and pos + count <= len(changes)):
            raise ValueError('Out-of-order, empty or truncated change.')
        end = offset + count
        out[offset:end] = changes[pos:pos + count]
        pos += count
    if len(out) != SIZE or digest(out) != S23:
        raise ValueError('Unexpected output. No image was saved.')
    return bytes(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stock', type=Path, help='Extracted MSI FW.024 scaler .bin')
    parser.add_argument('--check', action='store_true', help='Verify in memory without saving an image')
    args = parser.parse_args()
    target = Path.cwd() / NAME
    try:
        if args.stock.stat().st_size != SIZE or DELTA.stat().st_size > SIZE:
            raise ValueError('Unexpected input size. Select the extracted FW.024 scaler .bin.')
        result = rebuild(args.stock.read_bytes(), DELTA.read_bytes())
        if not args.check:
            with target.open('xb') as f:
                f.write(result)
            if target.read_bytes() != result:
                raise ValueError('Disk verification failed. Do not use the output file.')
            print('Wrote and verified', target)
        print('S23 SHA-256', digest(result))
    except FileExistsError:
        parser.error('Output already exists. No overwrite. Use a new folder or --check.')
    except (ValueError, OSError, zlib.error, struct.error) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
