import socket

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind(('0.0.0.0', 9999))
servidor.listen(1)
print("[*] Servidor Linux agurdando conexao...")
conexao, celular_ip = servidor.accept()
print(f"[*] Celular conectado: {celular_ip}")
while True:
        comando = input("Comando_Android> ")
        if comando.lower() == 'sair':
                conexao.close()
                break
        if not comando.strip():
                continue
        conexao.send(comando.encode())
        resposta = conexao.recv(16384)
        print(resposta.decode(errors='ignore'))

