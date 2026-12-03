import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 5000))

while True:
    msg = input("Client: ")
    client.send(msg.encode())
    if msg == 'exit':
        break
    data = client.recv(1024).decode()
    if not data or data == 'exit':
        break
    print(f"Server: {data}")

client.close()