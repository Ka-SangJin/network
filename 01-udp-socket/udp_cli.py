from socket import *

svrIp = '127.0.0.1'
svrPort = 20000
svrSocket = (svrIp, svrPort)


def main():
    # socket.socket(family, type, proto, fileno)
    #   family: address type (AF_INET, AF_INET6, AF_UNIX, etc.)
    #   type: the type of the socket (SOCK_STREAM, SOCK_DGRAM, SOCK_RAW, etc.)
    cliSocket = socket(AF_INET, SOCK_DGRAM)
    # family: AF_INET for IPv4
    # type: SOCK_DGRAM for UDP

    while True:
        message = input('>> ')
        if message == '!exit':
            cliSocket.sendto(message.encode(), svrSocket)
            svrMsg, svrAddress = cliSocket.recvfrom(2048)
            print(f'{svrMsg.decode()}')
            break
        else:
            cliSocket.sendto(message.encode(), svrSocket)
            svrMsg, svrAddr = cliSocket.recvfrom(2048)
            print(f'{svrMsg.decode()}')

    cliSocket.close()


if __name__ == '__main__':
    main()