import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('127.0.0.1', 5000))
server.listen(1)

conn, addr = server.accept()

while True:
    data = conn.recv(1024).decode()
    if not data or data == 'exit':
        break
    print(f"Client: {data}")
    msg = input("Server: ")
    conn.send(msg.encode())
    if msg == 'exit':
        break

conn.close()
server.close()