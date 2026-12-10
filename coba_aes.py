import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

key = os.urandom(32)
aes = AESGCM(key)

pesan = b"Nilai Mahasiswa C: 78"
nonce = os.urandom(12)

terenskripsi = aes.encrypt(nonce, pesan, None)
print("terenskripsi:", terenskripsi)
# rusak = bytearray(terenskripsi)
# rusak[0] = rusak[0] ^ 1
# terenskripsi = bytes(rusak)
from cryptography.exceptions import InvalidTag

try:
    asli = aes.decrypt(nonce, terenskripsi, None)
    print("didekripsi:", asli)
except InvalidTag:
    print("GAGAL: data terenkripsi telah diubah! Dekripsi ditolak.")