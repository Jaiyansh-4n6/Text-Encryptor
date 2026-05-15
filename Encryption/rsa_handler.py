from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

import base64

# Generate RSA Key pair

def generate_rsa_keys():
    try:
        key = RSA.generate(2048)   # generate 2048-bit RSA key pair
        private_key = key.export_key().decode()    # export private key
        public_key = key.publickey().export_key().decode()   # export public key
        return public_key, private_key
    except Exception as error:
        raise Exception(f"RSA key Generation Error: {str(error)}")

# Encryption Using RSA

def encrypt_rsa(plain_text: str, public_key: str) -> str:        # plain text -> base 64 data
    try:
        rsa_public_key = RSA.import_key(public_key)  # import public key
        cipher = PKCS1_OAEP.new(rsa_public_key)      # create cipher using OAEP padding
        encrypted_bytes = cipher.encrypt(plain_text.encode())   # encrypt plain text
        encoded_result = base64.b64encode(encrypted_bytes).decode()   # encrypted bytes -> base64
        return encoded_result
    
    except ValueError:
        raise Exception("Invalid Public Key!")
    except Exception as error:
        raise Exception(f"RSA Encryption Error: {str(error)}")

# Decryption Using RSA

def decrypt_rsa(encrypted_text: str, private_key: str) -> str:        # encrypted text -> plain text
    try:
        rsa_private_key = RSA.import_key(private_key)    # import private key
        cipher = PKCS1_OAEP.new(rsa_private_key)         # create cipher using OAEP padding
        
        try:
             encrypted_bytes = base64.b64decode(encrypted_text)     # decode base64 encrypted text
        except Exception:
            raise Exception("Corrupted Encrypted Data!")
        
        try:
            decrypted_data = cipher.decrypt(encrypted_bytes)     # decrypting encypted bytes 
        except ValueError:
            raise Exception("Invalid Private Key!")
        return decrypted_data.decode()
    except Exception as error:
        raise Exception(str(error))


        

