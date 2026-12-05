from socket import *


def main():
    svrPort = 20001
    svrSocket = socket(AF_INET, SOCK_STREAM)
    svrSocket.bind(('', svrPort))
    svrSocket.listen(1)

    print('The sever is ready to recieve')
    connectionSocket, cliaddr = svrSocket.accept()

    while True:
        msg = connectionSocket.recv(2048).decode()
        if msg == '0000':
            print(f'{cliaddr}: connection end')
            connectionSocket.send('[Server] Goodbye'.encode())
            connectionSocket.close()
            break
        else:
            print(f'{cliaddr}: {msg}')
            svrMsg = '[Server] Your message has been successfully sent'
            connectionSocket.send(svrMsg.encode())

    svrSocket.close()


if __name__ == '__main__':
    main()