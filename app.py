import streamlit as st
from Encryption.aes_handler import encrypt_aes, decrypt_aes
from Encryption.des_handler import encrypt_des, decrypt_des
from Encryption.rsa_handler import encrypt_rsa, decrypt_rsa, generate_rsa_keys

if "encrypted_text" not in st.session_state:
    st.session_state.encrypted_text = ""

if "decrypted_text" not in st.session_state:
    st.session_state.decrypted_text = ""

if "public_key" not in st.session_state:
    st.session_state.public_key = ""

if "private_key" not in st.session_state:
    st.session_state.private_key = ""

# streamlit page configure
st.set_page_config(
    page_title = "Text Encyption Tool",
    page_icon = "🔐",
    layout = "wide"
)

# Title Section
st.title("Text Encryption Tool 🔐 ")

st.markdown("""
Encrypt and Decrypt Text Securely Using Modern Cryptographic Algorithms.
""")
 
# Sidebar
st.sidebar.header("Encryption Settings")

algorithm = st.sidebar.selectbox(
    "Select Algorithm",
    ["AES", "DES", "RSA"]
)
 # clear old input/output after witching algorithms 
if "previous_algorithm" not in st.session_state:
    st.session_state.previous_algorithm = algorithm

if st.session_state.previous_algorithm != algorithm:

    # Clear outputs
    st.session_state.encrypted_text = ""
    st.session_state.decrypted_text = ""

    # Clear AES/DES keys
    st.session_state.secret_key = ""
    st.session_state.decrypt_key = ""

    # Clear RSA keys
    st.session_state.public_key = ""
    st.session_state.private_key = ""

    # Clear text inputs
    st.session_state.plain_text = ""
    st.session_state.encrypted_input = ""

    # Update algorithm tracker
    st.session_state.previous_algorithm = algorithm

if algorithm =="AES":
    st.sidebar.info("AES-256 Encryption is Currently Enabled.")
elif algorithm =="DES":
    st.sidebar.warning("DES Enctyption is Currently Enabled but it is outdated and less secure ")
elif algorithm == "RSA":
    st.sidebar.success("RSA Encryption is currently enabled, it usesPublic and Private key Based Encryption")

# RSA Key Generation Section

if algorithm == "RSA":
    st.subheader("RSA Key Generation")
    generate_keys_button = st.button("Generate RSA Keys")

    if generate_keys_button:
        try:
            public_key, private_key = generate_rsa_keys()
            st.session_state.public_key = public_key
            st.session_state.private_key = private_key
            st.success("RSA Keys Generated Successfully.")
        except Exception as error:
            st.error(str(error))

    rsa_left_col, rsa_right_col = st.columns(2)

    with rsa_left_col:
        st.text_area(
            "Public Key",
            height = 250,
            key = "public_key"
        )

    with rsa_right_col:

        st.text_area(
            "Private Key",
            height = 250,
            key = "private_key"
        )

# Main Layout
left_col, right_col = st.columns(2)

# Left Pannel (input)
with left_col:
    if algorithm == "RSA":
        st.subheader("RSA Encryption")
    else:
        st.subheader("Input")
    
    plain_text = st.text_area(
        "Enter Text",
        height = 250,
        placeholder = "Type Your Text here...",
        key = "plain_text"
    )
    if algorithm != "RSA":
        secret_key = st.text_input(
        "Enter Secret Key",
        type = "password",
        placeholder = "Enter Secure Encryption Key",
        key = "secret_key"
    )
        
    encrypt_button = st.button(
        "Encrypt Text"
    )

# Encryption logic
if encrypt_button:
    if not plain_text.strip():
        st.error("Please Enter text to Encrypt!")

    elif algorithm == "RSA" and not st.session_state.public_key.strip():
        st.error("Please Generate RSA Keys!")

    elif algorithm != "RSA" and not secret_key.strip():
        st.error("Please Enter a Secret Key!")
        
    else:
        try:
            if algorithm == "AES":
                encrypted_result = encrypt_aes(
                plain_text,
                secret_key
            )
            elif algorithm ==  "DES":
                encrypted_result = encrypt_des(
                    plain_text,
                    secret_key
                )
            elif algorithm == "RSA":
                if not st.session_state.public_key.strip():
                    st.error("Please Generate RSA Keys!")
                else:
                    encrypted_result = encrypt_rsa(
                        plain_text,
                        st.session_state.public_key
                    )

            st.session_state.encrypted_text = encrypted_result
            st.success("Text encrypted successfully.")

        except Exception as error:
            st.error(str(error))

# Right Pannel (output)
with right_col:
    st.subheader("Output")
    st.text_area(
        "Encrypted Output",
        st.session_state.encrypted_text,
        height = 250,
        disabled = True
        )

# Divider
st.divider()

# Decryption Section
decrypt_left_col, decrypt_right_col = st.columns(2)

# Left Pannel (input)
with decrypt_left_col:
    if algorithm == "RSA":
        st.subheader("RSA Decryption")
    else:
        st.subheader("Decrypt Text")
    
    encrypted_input = st.text_area(
        "Enter Encrypted Text",
        height = 250,
        placeholder = "Paste Encrypted Text here...",
        key = "encrypted_input"
    )
    if algorithm != "RSA":
        decrypt_key = st.text_input(
            "Enter Decryption Key",
            type = "password",
            placeholder = "Enter DecryptionKey",
            key = "decrypt_key"
        )
    decrypt_button = st.button("Decrypt Text")

# Decryption Logic 
if decrypt_button:

    if not encrypted_input.strip():
        st.error("Please Enter Encrypted Text!")
    
    elif algorithm == "RSA" and not st.session_state.private_key.strip():
        st.error("Please Generate RSA Keys!")

    elif algorithm != "RSA" and not decrypt_key.strip():
        st.error("please Enter a Decryption Key!")

    else:
        try:
            if algorithm == "AES":
                decrypted_result = decrypt_aes(
                encrypted_input,
                decrypt_key
            )
            elif algorithm == "DES":
                decrypted_result = decrypt_des(
                    encrypted_input,
                    decrypt_key
                )
            elif algorithm == "RSA":
                if not st.session_state.private_key.strip():
                    st.error("Please Generate RSA Keys First!")
                else:
                    decrypted_result = decrypt_rsa(
                        encrypted_input,
                        st.session_state.private_key
                    )

            st.session_state.decrypted_text = decrypted_result
            st.success("Text Decrypted Successfully.")

        except Exception as error:
            st.error(f"Decryption failed: {str(error)}")


# Right Pannel (output)
with decrypt_right_col:
    st.subheader("Output")
    st.text_area(
        "Decrypted Text",
        st.session_state.decrypted_text,
        height = 250,
        disabled = True
    )



