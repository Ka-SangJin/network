import socket, threading
import sys
import signal
import time


class Room:  # 채팅방 클래스.
    def __init__(self):
        self.clients = []

    def addClient(self, c):  # c: 클라이언트. 클라이언트 1명씩 전담하는 쓰레드
        self.clients.append(c)

    def delClient(self, c):
        self.clients.remove(c)

    def sendMsgAll(self, msg):  # 채팅방에 있는 모든 사람한테 메시지 전송
        for c in self.clients:
            c.sendMsg(f'[SVR] {msg}')


class ChatClient:  # 클라이언트
    def __init__(self, r, soc, cli_addr):
        self.room = r  # 채팅방. Room 객체
        self.id = None  # 사용자 id
        self.soc = soc  # 사용자와 1:1 통신할 소켓
        self.cli_addr = cli_addr

    def exitMsg(self):
        self.room.delClient(self)
        self.room.sendMsgAll(msg)
        self.soc.close()

    def sendMsg(self, msg):
        self.soc.sendall(msg.encode())

    def readMsg(self):
        try:
            self.msg = self.soc.recv(1024).decode()
            if '//userID::' in self.msg:
                self.id = self.msg.split('//userID::')[-1]
            else:
                self.id = self.cli_addr

            msg = self.id + '님이 입장하셨습니다'
            self.room.sendMsgAll(msg)

            while True:
                msg = self.soc.recv(1024).decode()  # 사용자가 전송한 메시지 읽음
                if not msg:
                    break  # 클라이언트 연결 끊김
                if '!exit' in msg:  # 종료 메시지이면 루프 종료
                    break
                print(f'[Receive] {msg}')
                self.room.sendMsgAll(msg)  # 모든 사용자에 메시지 전송

            self.room.sendMsgAll(self.id + '님이 퇴장하셨습니다.')
        except:
            pass
        finally:
            self.room.delClient(self)
            self.soc.close()
            msg = f'[{self.id}] has been leave'
            self.room.sendMsgAll(msg)


class ChatServer:
    ip = '127.0.0.1'
    port = 20003

    def __init__(self):
        self.server_soc = None  # 서버 소켓 (대문)
        self.room = Room()
        self.running = True

    def open(self):
        self.server_soc = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_soc.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server_soc.bind((ChatServer.ip, ChatServer.port))
        self.server_soc.listen()
        self.server_soc.settimeout(2.0)  # 2초마다 accept 타임아웃 (서버 종료에 사용)

    def run(self):
        self.open()
        print('Echo server start')
        try:
            while self.running:
                try:
                    client_soc, cli_addr = self.server_soc.accept()
                    print(cli_addr, 'joins')
                    c = ChatClient(self.room, client_soc, cli_addr)
                    self.room.addClient(c)
                    print('clients:', self.room.clients)
                    th = threading.Thread(target=c.readMsg)
                    th.start()
                except socket.timeout:
                    time.sleep(0.02)  # KeyboardInterrupt를 식별할 수 있도록 0.02초 sleep
                    continue
                except OSError:
                    break
        except KeyboardInterrupt:
            print('\n[SIG] KeyboardInterrupt received. Shutting down the ChatServer')
            self.running = False
        finally:
            print('[SVR] Closing sockets...')
            for c in self.room.clients:
                try:
                    c.soc.close()
                except:
                    pass
            self.server_soc.close()
            sys.exit(0)


def main():
    cs = ChatServer()
    cs.run()


if __name__ == '__main__':
    main()