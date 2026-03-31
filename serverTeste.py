import socket

host = "127.0.0.1"
porta = 9999

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, porta))
server.listen()

print(f"[+] Servidor rodando em {host}:{porta}")

while True: 
    client,addr = server.accept()
    print(f"[+] Cenção recebida de {addr}")

    client.send(b"servidoir FAKE aqui \n")
    client.close()