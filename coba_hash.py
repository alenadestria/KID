import hashlib

pesan = "Halo nama aku Alena Destria!"
hasil = hashlib.sha256(pesan.encode()).hexdigest()
print(hasil)