#!/usr/bin/env python3
import socket
import sys
import threading

def handle_client(conn, addr):
    print(f"[+] Client ulandi: {addr[0]}:{addr[1]}")
    conn.settimeout(60)
    while True:
        try:
            cmd = input("CMD> ")
            if not cmd:
                continue
            conn.send((cmd + "\n").encode())
            if cmd.lower() == "exit":
                break
            output = ""
            while True:
                try:
                    line = conn.recv(4096).decode()
                    if not line:
                        break
                    output += line
                    if "__CMD_END" in line:
                        break
                except socket.timeout:
                    break
            print(output.replace("__CMD_END", ""))
        except (ConnectionResetError, BrokenPipeError, KeyboardInterrupt):
            break
    conn.close()
    print("[+] Client uzildi")

def main():
    host = "0.0.0.0"
    port = 4444
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((host, port))
    server.listen(5)
    print(f"[+] Listener {host}:{port} da ishga tushdi")
    print("[+] Client ulanishini kutmoqda...")
    while True:
        try:
            conn, addr = server.accept()
            threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()
        except KeyboardInterrupt:
            print("\n[+] Server to'xtatildi")
            server.close()
            sys.exit()

if __name__ == "__main__":
    main()