"""
File Encryption Tool
--------------------
This script provides a very simple XOR-based encryption and decryption
mechanism for files. It is **not** suitable for real-world security
but serves to illustrate how symmetric encryption works. Provide a
secret key and the tool will XOR the file bytes with the key. The
same operation decrypts the file.

Usage:
    python file_encryption_tool.py --mode encrypt --input plain.txt --output encrypted.bin --key secret
    python file_encryption_tool.py --mode decrypt --input encrypted.bin --output decrypted.txt --key secret
"""

import argparse
from itertools import cycle


def xor_cipher(data: bytes, key: bytes) -> bytes:
    return bytes(b ^ k for b, k in zip(data, cycle(key)))


def process_file(mode: str, input_path: str, output_path: str, key: str) -> None:
    with open(input_path, 'rb') as infile:
        data = infile.read()
    result = xor_cipher(data, key.encode())
    with open(output_path, 'wb') as outfile:
        outfile.write(result)
    print(f"{mode.title()}ion complete: {output_path}")


def main():
    parser = argparse.ArgumentParser(description='XOR file encryption/decryption tool')
    parser.add_argument('--mode', choices=['encrypt', 'decrypt'], required=True, help='Operation mode')
    parser.add_argument('--input', required=True, help='Path to input file')
    parser.add_argument('--output', required=True, help='Path to output file')
    parser.add_argument('--key', required=True, help='Secret key')
    args = parser.parse_args()
    process_file(args.mode, args.input, args.output, args.key)


if __name__ == '__main__':
    main()
