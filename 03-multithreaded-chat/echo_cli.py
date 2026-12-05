import threading
import socket
import tkinter as tk
import sys


class UiChatClient:
    svrIP = '127.0.0.1'
    svrPort = 20003
    buffer = 1024

    def __init__(self):
        self.userID = None
        self.conn_soc = None  # 서버와 연결된 소켓
        self.win = None  # 메시지 입력 창
        self.idCont = None
        self.chat_entry = None  # 내가 입력한 메시지
        self.sendBtn = None  # 메시지 전송 버튼
        self.id_entry = None
        self.idBtn = None

    def setID(self):
        self.id_win = tk.Tk()
        self.id_win.title('ID Creation')
        self.id_win.geometry('350x80+100+100')  # 창크기
        self.idCont = tk.Label(self.id_win, width=20, text='set your name')
        self.idCont.pack()
        self.id_entry = tk.Entry(self.id_win, width=20)  # 문자열 입력
        self.id_entry.pack()
        self.idBtn = tk.Button(
            self.id_win, width=10,
            text='set',
            command=self.getID_from_btn)  # 버튼 생성
        self.idBtn.pack()
        self.id_win.mainloop()

    def getID_from_btn(self):
        self.userID = self.id_entry.get()
        print(f'userID: {self.userID}')
        self.conn_soc.send(f'//userID::{self.userID}'.encode())
        self.id_win.destroy()

    def exit(self):
        try:
            self.sendMsg(msg_type='EXIT')
        finally:
            if self.conn_soc:
                self.conn_soc.close()
            self.win.destroy()

    def setWindow(self):
        self.win = tk.Tk()
        self.win.title(f'[{self.userID}] Input window')
        self.win.geometry('400x80+100+80')  # 창크기
        self.chat_entry = tk.Entry(self.win, width=30)  # 문자열 입력
        self.chat_entry.grid(row=0, column=0)  # Entry 객체 위치 입력
        self.sendBtn = tk.Button(self.win, width=10, text='Send', command=self.sendMsg)  # 버튼 생성
        self.sendBtn.grid(row=0, column=1)  # 버튼 위치 입력
        self.exitBtn = tk.Button(self.win, width=10, text='Exit', command=self.exit)
        self.exitBtn.grid(row=0, column=2)

    def conn(self):
        self.conn_soc = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.conn_soc.connect((UiChatClient.svrIP, UiChatClient.svrPort))

    def sendMsg(self, msg_type=None):
        msg = self.chat_entry.get()
        self.chat_entry.delete(0, tk.END)
        self.chat_entry.config(text='')
        if msg_type == 'EXIT' or msg == '!exit':
            full_msg = f'[{self.userID}] !exit'
            try:
                self.conn_soc.sendall(full_msg.encode())
            except:
                pass
            self.conn_soc.close()
            return
        else:
            full_msg = f'[{self.userID}]: {msg}'
            self.conn_soc.sendall(full_msg.encode())

    def recvMsg(self):
        try:
            while True:
                full_msg = self.conn_soc.recv(UiChatClient.buffer).decode()
                if not full_msg:
                    break
                print(full_msg)
        except:
            pass
        finally:
            print('Program ends')
            self.win.quit()

    def run(self):
        self.conn()  # 클라이언트 소켓 생성
        self.setID()  # 클라이언트 닉네임 생성
        self.setWindow()  # 입력 창 생성
        th = threading.Thread(target=self.recvMsg)  # 메시지 수신 (쓰레드)
        th.start()
        self.win.mainloop()


def main():
    conn = UiChatClient()
    conn.run()


if __name__ == '__main__':
    main()