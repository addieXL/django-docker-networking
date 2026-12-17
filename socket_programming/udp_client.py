
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

client.sendto(
    "Hello UDP Server!".encode(),
    ("127.0.0.1", 5001)
)

response, address = client.recvfrom(1024)

print("Server says:", response.decode())

client.close()
