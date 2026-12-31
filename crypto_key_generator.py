#!/usr/bin/env python3
import hashlib
import os
from cryptography.hazmat.primitives.asymmetric.ec import ECDSA
from cryptography.hazmat.primitives import serialization

def generate_btc_key():
    # Bitcoin uses ECDSA secp256k1 curve
    from cryptography.hazmat.primitives.hashes import SHA256
    from cryptography.hazmat.backends.openssl import backends
    
    # Use OpenSSL backend for EC key generation
    private_key = ECDSA.new(
        backend=backends.openssl,
        curve='secp256k1'
    )
    public_key = private_key.public_key()
    
    # WIF (Wallet Import Format)
    version = b'\x04\x87'  # mainnet
    compressed = b'\x01'
    key = version + public_key.serialize_der() + compressed
    return private_key, public_key.hex(), key.hex()

def generate_eth_key():
    # Ethereum uses the same ECDSA secp256k1
    private_key = ECDSA.new(
        private_num=SHA256(os.urandom(32)).int_to_bytes()
    )
    public_key = private_key.public_key()
    address = public_key.to_address()  # Ethereum address (20 chars hex)
    return private_key, address

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        if sys.argv[1] == 'btc':
            priv, pub, wif = generate_btc_key()
            print(f'Private: {priv.hex()}')
            print(f'Public: {pub}')
            print(f'WIF: {wif.hex()}')
        elif sys.argv[1] == 'eth':
            priv, addr = generate_eth_key()
            print(f'Private: {priv.hex()}')
            print(f'Address: {addr}')
        else:
            priv, pub, wif = generate_btc_key()
            priv2, addr = generate_eth_key()
            print('Bitcoin:')
            print(f'  Private: {priv.hex()}')
            print(f'  Public: {pub}')
            print('Ethereum:')
            print(f'  Private: {priv2.hex()}')
            print(f'  Address: {addr}')
    else:
        print('Usage: python crypto_key_generator.py [btc|eth|both]')