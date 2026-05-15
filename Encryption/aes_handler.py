from Crypto.Cipher import AES 
from Crypto.Random import get_random_bytes 
from Crypto.Util.Padding import pad, unpad 

import base64
import hashlib

# Generate Secure AES keys 

def generate_aes_key(user_key: str) -> bytes:
    return hashlib.sha256(user_key.encode()).digest()  # user provide key -> 32-byte AES key (using sha256 hashing )

# Encryption using AES 

def encrypt_aes(plain_text: str, user_key: str) -> str:     # plain text -> encrypted base64 data 
    try:
        aes_key = generate_aes_key(user_key)   # generate AES key
        iv = get_random_bytes(16)              # generate random iv 
        cipher = AES.new(aes_key, AES.MODE_CBC, iv)   #create AES cipher with generated key
        encrypted_bytes = cipher.encrypt(pad(plain_text.encode(), AES.block_size))     # encrypt the text and pad to fit in the AES block
        combined_data = iv + encrypted_bytes       # combine iv and encrypted data to store together    (iv stored for decryption)
        encoded_result = base64.b64encode(combined_data).decode()    # encode the combined data to base 64 for bettter storage
        return encoded_result
    except Exception as error:
        raise Exception(f"AES Encryption Error: {str(error)}")
    
# Decryption using AES

def decrypt_aes(encrypted_text: str, user_key: str) -> str:     # encrypted text -> decrypted plain text
    try:
        aes_key = generate_aes_key(user_key)

        try:
            combined_data = base64.b64decode(encrypted_text)
        except Exception:
            raise Exception("Corrupted Data")
        
        iv = combined_data[:16]
        encrypted_bytes = combined_data[16:]
        cipher = AES.new(aes_key, AES.MODE_CBC, iv)
        
        try:
            decrypted_data = unpad(cipher.decrypt(encrypted_bytes), AES.block_size)
        except ValueError:
            raise Exception("Invalid Decryption Key")
        return decrypted_data.decode()
    except Exception as error:
        raise Exception(str(error))

    



