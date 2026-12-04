import socket
import threading

PORT = 5050

HEADER = 64
FORMAT = 'utf-8'
DISCONNECT_MSG = "!DISCONNECTED"
SERVER = socket.gethostbyname(socket.gethostname()) ## get ip automatically
ADDR = (SERVER, PORT)


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDR)

def handle_client(conn, addr):

  print(f"[NEW CONNECTION] {addr} connected.")
  
  connected = True
  while connected:
    msg_length = conn.recv(HEADER).decode(FORMAT)
    msg_length = int(msg_length)
    msg = conn.recv(msg_length).decode(FORMAT)
    print(f"[{addr}] {msg}")

def start():
  server.listen()
  while True:
    conn, addr = server.accept()
    thread = threading.Thread(target = handle_client, args = (conn, addr))
    thread.start()
    print(f"[ACTIVE CONNECTIONS] {threading.activeCount() - 1}")

print("[STARTING] server is starting ...")
start()



















