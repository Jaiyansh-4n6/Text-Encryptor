import streamlit as st
from Encryption.aes_handler import encrypt_aes, decrypt_aes
from Encryption.des_handler import encrypt_des, decrypt_des

if "encrypted_text" not in st.session_state:
    st.session_state.encrypted_text = ""

if "decrypted_text" not in st.session_state:
    st.session_state.decrypted_text = ""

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
    ["AES", "DES"]
)

if algorithm =="AES":
    st.sidebar.info("AES-256 is Currently Enabled.")
elif algorithm =="DES":
    st.sidebar.warning("DES is Currently Enabled but it is outdated and less secure ")

# Main Layout
left_col, right_col = st.columns(2)

# Left Pannel (input)
with left_col:
    st.subheader("Input")
    plain_text = st.text_area(
        "Enter Text",
        height = 250,
        placeholder = "Type Your Text here..."
    )
    secret_key = st.text_input(
        "Enter Secret Key",
        type = "password",
        placeholder = "Enter Secure Encryption Key"
    )
    encrypt_button = st.button(
        "Encrypt Text"
    )

# Encryption logic
if encrypt_button:
    if not plain_text.strip():
        st.error("Please Enter text to Encrypt!")
    elif not secret_key.strip():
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
    st.subheader("Decrypt text")
    encrypted_input = st.text_area(
        "Enter Encrypted Text",
        height = 250,
        placeholder = "Paste Encrypted Text here..."
    )
    decrypt_key = st.text_input(
        "Enter Decryption Key",
        type = "password",
        placeholder = "Enter decryption Key"
    )
    decrypt_button = st.button("Decrypt Text")

# Decryption Logic 
if decrypt_button:

    if not encrypted_input.strip():
        st.error("Please Enter Encrypted Text!")

    elif not decrypt_key.strip():
        st.error("Please Enter a Decryption Key!")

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



