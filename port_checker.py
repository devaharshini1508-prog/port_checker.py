import socket

host = input("Enter host: ")
port = int(input("Enter port: "))

with socket.socket() as s:
    s.settimeout(2)
    print("OPEN" if s.connect_ex((host, port)) == 0 else "CLOSED")
