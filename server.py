
import socket

# Sunucunun IP adresi ve port numarası
HOST = "127.0.0.1"
PORT = 5000

# TCP sunucu soketi oluştur
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Sunucuyu IP ve porta bağla
server.bind((HOST, PORT))

# Bağlantı beklemeye başla
server.listen(1)

print(f"Sunucu {HOST}:{PORT} adresinde dinliyor...")

# Bir istemcinin bağlanmasını bekle
connection, address = server.accept()

print(f"Bağlantı geldi: {address}")

# İstemciye karşılama mesajı gönder
connection.sendall("Toplama sunucusuna hoş geldiniz!".encode())

# Birinci sayıyı iste
connection.sendall("Lütfen birinci sayıyı girin:".encode())
number1 = int(connection.recv(1024).decode())

# İkinci sayıyı iste
connection.sendall("Lütfen ikinci sayıyı girin:".encode())
number2 = int(connection.recv(1024).decode())

# Toplama işlemini sunucu yapar
result = number1 + number2

print(f"Gelen sayılar: {number1} ve {number2} -> Sonuç: {result}")

# Sonucu istemciye gönder
message = f"Sonuç: {number1} + {number2} = {result}"
connection.sendall(message.encode())

print("İstemci bağlantısı kapandı.")

# Bağlantıları kapat
connection.close()
server.close()
