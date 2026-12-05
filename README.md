## 1. UDP Socket
- UDP를 이용한 클라이언트와 서버 간 메시지 송수신
- `sendto()`, `recvfrom()` 사용

## 2. TCP Socket
- TCP를 이용한 클라이언트와 서버 간 연결 및 통신
- `connect()`, `accept()`, `send()`, `recv()` 사용

## 3. Multithreaded Chat
- 스레드를 이용한 다중 클라이언트 채팅 서버 구현
- Tkinter를 이용한 채팅 클라이언트 GUI 구현

## 실행 방법

각 폴더에서 서버를 먼저 실행한 후 클라이언트를 실행합니다.

```bash
# UDP
python udp_svr.py
python udp_cli.py

# TCP
python tcp_svr.py
python tcp_cli.py

# Chat
python echo_svr.py
python echo_cli.py
```
