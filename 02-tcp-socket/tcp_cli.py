from socket import *


def main():
    svrIp = '127.0.0.1'
    svrPort = 20001
    # SOCK_STREAM: socket type for TCP
    cliSocket = socket(AF_INET, SOCK_STREAM)
    cliSocket.connect((svrIp, svrPort))
    print('Communication starts (0000 to terminate).')

    while True:
        message = input('Input message : ')
        if message == '0000':
            cliSocket.send(message.encode())
            svrMsg = cliSocket.recv(2048)
            print(f'{svrMsg.decode()}')
            break
        else:
            cliSocket.send(message.encode())
            svrMsg = cliSocket.recv(2048)
            print(f'{svrMsg.decode()}')

    cliSocket.close()


if __name__ == '__main__':
    main()