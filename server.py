# import socket
# import threading

#
# # Cấu hình server socket
# HOST = "0.0.0.0"  # Lắng nghe trên tất cả các IP
# PORT = 12345  # Cổng kết nối

# clients = {}  # Danh sách client {socket: nickname}
# lock = threading.Lock()

# # Khởi tạo server socket
# server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# server_socket.bind((HOST, PORT))
# server_socket.listen(5)

# print(f"Server đang chạy trên {HOST}:{PORT}")


# def broadcast(message, sender_socket=None):
# # Gửi tin nhắn đến tất cả client trừ người gửi
#     with lock:
#         for client in clients.keys():
#             if client != sender_socket:
#                 try:
#                     client.sendall(message.encode("utf-8"))
#                 except:
#                     client.close()
#                     del clients[client]


# def handle_client(client_socket):
# # Xử lý client khi kết nối
#     try:
#         # Nhận nickname từ client
#         nickname = client_socket.recv(1024).decode("utf-8")
#         with lock:
#             clients[client_socket] = nickname

#         print(f"{nickname} đã tham gia phòng chat!")
#         broadcast(f"{nickname} đã tham gia phòng chat!", client_socket)

#         # Lắng nghe tin nhắn từ client
#         while True:
#             message = client_socket.recv(1024).decode("utf-8")
#             if not message:
#                 break
#             broadcast(f"{nickname}: {message}", client_socket)

#     except:
#         pass
#     finally:
#         with lock:
#             print(f"{nickname} đã rời phòng chat!")
#             broadcast(f"{nickname} đã rời phòng chat!", client_socket)
#             del clients[client_socket]
#         client_socket.close()


# while True:
#     client_socket, addr = server_socket.accept()
#     print(f"Kết nối mới từ {addr}")

#     # Chạy luồng xử lý client mới
#     threading.Thread(target=handle_client, args=(client_socket,)).start()


import socket
import threading

# Cấu hình server socket
HOST = "0.0.0.0"  # Lắng nghe trên tất cả các IP
PORT = 12345  # Cổng kết nối

clients = {}  # Danh sách client {socket: nickname}
lock = threading.Lock()

# Khởi tạo server socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(5)

print(f"Server đang chạy trên {HOST}:{PORT}")


def broadcast(message, sender_socket=None):
# Gửi tin nhắn đến tất cả client và hiển thị trên server
    with lock:
        print(message)  # Hiển thị tin nhắn trên server
        for client in clients.keys():
            if client != sender_socket:
                try:
                    client.sendall(message.encode("utf-8"))
                except:
                    client.close()
                    del clients[client]


def handle_client(client_socket):
# Xử lý client khi kết nối
    try:
        # Nhận nickname từ client
        nickname = client_socket.recv(1024).decode("utf-8")
        with lock:
            clients[client_socket] = nickname

        broadcast(f"{nickname} đã tham gia phòng chat!", client_socket)

        # Lắng nghe tin nhắn từ client
        while True:
            message = client_socket.recv(1024).decode("utf-8")
            if not message:
                break
            full_message = f"{nickname}: {message}"
            broadcast(full_message, client_socket)

    except:
        pass
    finally:
        with lock:
            print(f"{nickname} đã rời phòng chat!")
            broadcast(f"{nickname} đã rời phòng chat!", client_socket)
            del clients[client_socket]
        client_socket.close()


while True:
    client_socket, addr = server_socket.accept()
    print(f"Kết nối mới từ {addr}")

    # Chạy luồng xử lý client mới
    threading.Thread(target=handle_client, args=(client_socket,)).start()
