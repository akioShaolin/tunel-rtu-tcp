import socket

HOST = "127.0.0.1"
PORT = 5005

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind((HOST, PORT))
s.listen(5)

print(f"Servidor TCP escutando em {HOST}:{PORT}")

while True:
    conn, addr = s.accept()
    print("Conexão de", addr)
    with conn:
        while True:
            data = conn.recv(2048)
            if not data:
                break
            print(f"{addr[0]} -> {data.decode('utf-8', errors='replace')}")