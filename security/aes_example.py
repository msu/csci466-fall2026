import os
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

# Generate a 256-bit AES key from a shared secret
secret = "csci466"
key = hashlib.sha256(secret.encode()).digest()
iv = os.urandom(16)

message = "Hello, world!"

# Pad the plaintext to a multiple of the AES block size
padder = padding.PKCS7(128).padder()
padded_message = padder.update(message.encode()) + padder.finalize()

# Encrypt the message using AES-CBC
cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
encryptor = cipher.encryptor()
ciphertext = encryptor.update(padded_message) + encryptor.finalize()

# Decrypt using the same key and IV
decryptor = cipher.decryptor()
padded_plaintext = decryptor.update(ciphertext) + decryptor.finalize()

# Remove the padding
unpadder = padding.PKCS7(128).unpadder()
plaintext = unpadder.update(padded_plaintext) + unpadder.finalize()

print("Original message:", message)
print("IV:", iv.hex())
print("Ciphertext:", ciphertext.hex())
print("Decrypted message:", plaintext.decode())