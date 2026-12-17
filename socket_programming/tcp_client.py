
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("127.0.0.1", 5000))

client.sendall("Hello Server!".encode())

response = client.recv(1024).decode()

print("Server says:", response)

client.close()
