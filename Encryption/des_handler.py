from Crypto.Cipher import DES 
from Crypto.Random import get_random_bytes 
from Crypto.Util.Padding import pad, unpad 

import base64
import hashlib

# Generate Secure DES keys 

def generate_des_key(user_key: str) -> bytes:
    return hashlib.sha256(user_key.encode()).digest()[:8]  # user provide key -> 8-byte DES key (using sha256 hashing )

# Encryption using DES 

def encrypt_des(plain_text: str, user_key: str) -> str:     # plain text -> encrypted base64 data 
    try:
        des_key = generate_des_key(user_key)   # generate DES key
        iv = get_random_bytes(8)              # generate randome iv 
        cipher = DES.new(des_key, DES.MODE_CBC, iv)   #create DES cipher with generated key
        encrypted_bytes = cipher.encrypt(pad(plain_text.encode(), DES.block_size))     # encrypt the text and pad to fit in the DES block
        combined_data = iv + encrypted_bytes       # combine iv and encrypted data to store together    (iv stored for decryption)
        encoded_result = base64.b64encode(combined_data).decode()    # encode the combined data to base 64 for bettter storage
        return encoded_result
    except Exception as error:
        raise Exception(f"DES Encryption Error: {str(error)}")
    
# Decryption using DES

def decrypt_des(encrypted_text: str, user_key: str) -> str:     # encrypted text -> decrypted plain text
    try:
        des_key = generate_des_key(user_key)

        try:
            combined_data = base64.b64decode(encrypted_text)
        except Exception:
            raise Exception("Corrupted Data")
        
        iv = combined_data[:8]
        encrypted_bytes = combined_data[8:]
        cipher = DES.new(des_key, DES.MODE_CBC, iv)
        
        try:
            decrypted_data = unpad(cipher.decrypt(encrypted_bytes), DES.block_size)
        except ValueError:
            raise Exception("Invalid Decryption Key")
        return decrypted_data.decode()
    except Exception as error:
        raise Exception(str(error))

    



