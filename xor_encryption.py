# XOR Encryption and Decryption (4-bit)
# Author: Danuja Adikari

# Get 4-bit plaintext and key from user
plaintext = input("Enter 4-bit plaintext : ")
key = input("Enter 4-bit key : ")

# Convert binary strings to integers
plaintext_int = int(plaintext, 2)
key_int = int(key, 2)

# XOR operation for encryption
ciphertext_int = plaintext_int ^ key_int
ciphertext = format(ciphertext_int, '04b')  # convert to 4-bit binary

# XOR operation for decryption
decrypted_int = ciphertext_int ^ key_int
decrypted = format(decrypted_int, '04b')

# Display results
print("\n--- XOR Encryption & Decryption ---")
print(f"Plaintext      : {plaintext}")
print(f"Key            : {key}")
print(f"Ciphertext     : {ciphertext}")
print(f"Decrypted Text : {decrypted}")
