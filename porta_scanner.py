import socket

n = input ("Digite o IP ou site: ")

# lista de portas comuns 

portas = [21, 22, 23, 25, 80, 110, 139, 143, 443, 9999]

print(f"\nEscaneamendo {n}...\n")

for port in portas:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    resultado = s.connect_ex((n, port))

    if resultado ==0:
        print(f"[+] Porta {port} ABERTA ")
    else:
        print(f"[-] Porta {port} FECHADA ") 

    s.close()       