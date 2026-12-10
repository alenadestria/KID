import hashlib

HASH_ASLI = "5ee602b275a17e8d18cde3786cbe260089e59abc7613ac616844488244c332ca"

with open("surat rahasia.txt", "rb") as f:
    hash_sekarang = hashlib.sha256(f.read()).hexdigest()

if hash_sekarang == HASH_ASLI:
    print("AMAN, File surat rahasia.txt tidak berubah.")
else:
    print("BAHAYA, File surat rahasia.txt telah diubah!")