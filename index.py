# import hashlib

# something = hashlib.sha3_256()
# something.update(b"algo pasa aqui tio")
# something.update(b" aaa")

# print(something.hexdigest())

# a = 0b10101010
# b = 0b11110000

# result = a ^ b

# print(bin(result))

import os

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# Generate a 256-bit encryption key
key = AESGCM.generate_key(bit_length=256)

# Create an AES-GCM instance
aesgcm = AESGCM(key)

# Generate a unique nonce
nonce = os.urandom(12)

# Data to encrypt
plaintext = b"Hello, this is a secret!"

# Encrypt
ciphertext = aesgcm.encrypt(nonce, plaintext, None)

print(ciphertext)

# Decrypt
decrypted = aesgcm.decrypt(nonce, ciphertext, None)

print(decrypted)