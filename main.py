import socket
import threading

PORT = 5050

SERVER = socket.gethostbyname(socket.gethostname()) ## get ip automatically
ADDR = (SERVER, PORT)
HEADER = 64

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDR)





















