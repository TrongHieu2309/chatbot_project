import socket
import threading

SERVER_IP = "127.0.0.1"
SERVER_PORT = 12345

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((SERVER_IP, SERVER_PORT))

nickname = input("Nhập tên của bạn: ")
client_socket.send(nickname.encode())

def receive_messages():
    while True:
        try:
            message = client_socket.recv(1024).decode()
            if not message:
                break
            print(f"\n{message}")
        except:
            break

threading.Thread(target=receive_messages, daemon=True).start()

while True:
    message = input()
    client_socket.sendall(message.encode())

    if message.lower() == "exit":
        print("Đang thoát...")
        break

client_socket.close()
