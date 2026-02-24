import pygame, socket, threading

stop = False


def handle_new_game(cli1,cli2):
    decided = False
    while not decided:
        pos_b1 = cli1








def main():
    global stop
    server = socket.socket()
    server.bind(('111.1.55.3',1941))
    server.listen(10000)
    threads = []
    while not stop:
        c1 = server.accept()[0]
        c2 = server.accept()[0]
        t = threading.Thread(target=handle_new_game,args=(c1,c2))
        threads.append(t)
        t.start()















