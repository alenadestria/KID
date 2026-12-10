import hashlib

with open("surat rahasia.txt", "rb") as file:
    isi = file.read()

hasil = hashlib.sha256(isi).hexdigest()
print("SHA-256 surat rahasia.txt:", hasil)