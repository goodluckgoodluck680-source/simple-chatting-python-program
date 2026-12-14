import socket

target_ip = "127.0.0.1"
port = 4444
# socket object

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((target_ip, port))
server.listen(5)
print("waiting for incoming connection.........")
client, address = server.accept()
print("server is listening on", address)
while True:
    message = client.recv(1024)
    if not message:
        break
    print(f"client says:{message.decode()}")

    reply = input("Enter message to reply:")
    client.send(reply.encode())

client.close()
server.close()

input("Press Enter to exit......")
