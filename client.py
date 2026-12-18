
import socket

# Sunucunun IP adresi ve port numarası
HOST = "127.0.0.1"
PORT = 5000

# İstemci socket'i oluştur
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Sunucuya bağlan
client.connect((HOST, PORT))

print("Sunucuya bağlanıldı.")

# Sunucudan karşılama mesajını al
message = client.recv(1024).decode()
print("Sunucu:", message)

# Birinci sayıyı al ve sunucuya gönder
message = client.recv(1024).decode()
number1 = input("Sunucu: " + message + "\n> ")
client.sendall(number1.encode())

# İkinci sayıyı al ve sunucuya gönder
message = client.recv(1024).decode()
number2 = input("Sunucu: " + message + "\n> ")
client.sendall(number2.encode())

# Sunucudan sonucu al
result = client.recv(1024).decode()
print("Sunucu:", result)

print("Bağlantı kapatıldı.")

# İstemci bağlantısını kapat
client.close()
