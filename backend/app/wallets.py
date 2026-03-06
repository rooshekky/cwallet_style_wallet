import base64
import hashlib
import os
from cryptography.fernet import Fernet
from eth_account import Account

Account.enable_unaudited_hdwallet_features()

def _fernet():
    secret = os.getenv("APP_ENCRYPTION_SECRET", "replace-this-with-32-bytes-minimum")
    key = base64.urlsafe_b64encode(hashlib.sha256(secret.encode()).digest())
    return Fernet(key)

def create_eth_wallet():
    acct = Account.create()
    hd_account, mnemonic = Account.create_with_mnemonic()
    encrypted_pk = _fernet().encrypt(acct.key.hex().encode()).decode()
    return {
        "address": acct.address,
        "encrypted_private_key": encrypted_pk,
        "mnemonic": mnemonic,
    }
