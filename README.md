# FileEncryptionTool

A minimal XOR-based file encryption/decryption utility. This tool is
purely educational and should **not** be used to protect sensitive
information because XOR with a repeated key is trivial to break.

## Installation

This project requires no external libraries.

## Usage

Encrypt a file:

```bash
python file_encryption_tool.py --mode encrypt --input plain.txt --output encrypted.bin --key mysecret
```

Decrypt the file:

```bash
python file_encryption_tool.py --mode decrypt --input encrypted.bin --output decrypted.txt --key mysecret
```

Replace `plain.txt` with the path to your file and choose a secret key.
The same key must be used for encryption and decryption.
