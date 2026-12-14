# Bitcoin Wallet.dat Hash Extractor

A simple Python utility to extract password-cracking hashes from encrypted Bitcoin Core wallet.dat files.

## Features

- Extract hashes from Bitcoin Core wallet.dat files.
- Generate hash files for Hashcat and John the Ripper.
- Simple command-line interface.
- Lightweight Python implementation.

## Usage

```bash
python wallet2hash.py wallet.dat
```

The extracted hash will be saved as:

```text
wallet.dat.hash
```

## Password Recovery

After extracting the hash, you can use password recovery tools to test password candidates.

For online file password recovery services, visit:

[FilePasswordRecovery](https://www.filepasswordrecovery.com/)

## Disclaimer

Only use this tool with wallet files that you own or are explicitly authorized to analyze.

Never upload wallet files containing private keys or real cryptocurrency funds to public repositories or third-party services.
