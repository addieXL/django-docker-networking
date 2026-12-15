import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

HOST = "127.0.0.1"
PORT = 5000

server.bind((HOST, PORT))

server.listen()

print("TCP Server is waiting for a connection...")

client, address = server.accept()

print("Connected to:", address)

message = client.recv(1024).decode()
print("Client says:", message)

client.send("Hello from TCP Server!".encode())


client.close()
server.close()
