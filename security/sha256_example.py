import hashlib

message = "Hello, world!"

# Convert the string into bytes
message_bytes = message.encode()

# Compute the SHA-256 hash
hash_value = hashlib.sha256(message_bytes).hexdigest()

print("Original message:", message)
print("SHA-256 hash:", hash_value)