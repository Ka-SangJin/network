from socket import *

svrPort = 20000
svrIP = '127.0.0.1'
svrBinding = (svrIP, svrPort)


def main():
    # socket.socket(family, type, proto, fileno)
    #   family: address type (AF_INET, AF_INET6, AF_UNIX, etc.)
    #   type: the type of the socket (SOCK_STREAM, SOCK_DGRAM, SOCK_RAW, etc.)
    svrSocket = socket(AF_INET, SOCK_DGRAM)  # create a socket
    svrSocket.bind(svrBinding)  # bind the socket to local port number 20000
    print('The server is ready to receive')

    while True:  # infinite loop
        message, clientAddr = svrSocket.recvfrom(2048)
        message = message.decode()
        if message == '!exit':
            print(f'[{clientAddr}] connection end')
            modifiedMessage = '[Server] Goodbye'
            svrSocket.sendto(modifiedMessage.encode(), clientAddr)
            break
        else:
            print(f'[{clientAddr}] {message}')
            svrMsg = '[Server] Your message has been successfully sent'
            svrSocket.sendto(svrMsg.encode(), clientAddr)

    svrSocket.close()


if __name__ == '__main__':
    main()