"""Sirve esta carpeta por HTTP y abre el navegador. Cierre la ventana para detenerlo."""
import http.server
import os
import socket
import threading
import webbrowser

RAIZ = os.path.dirname(os.path.abspath(__file__))
PUERTO_PREFERIDO = 8799


def puerto_libre(desde):
    for p in range(desde, desde + 50):
        with socket.socket() as s:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                s.bind(("127.0.0.1", p))
            except OSError:
                continue
            return p
    raise SystemExit("No hay puerto libre entre %d y %d" % (desde, desde + 49))


class Manejador(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=RAIZ, **kw)

    def log_message(self, fmt, *args):  # silencio: no ensuciar la ventana
        pass


def main():
    puerto = puerto_libre(PUERTO_PREFERIDO)
    url = "http://localhost:%d/" % puerto
    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", puerto), Manejador)
    print("TRADPROF — sitio local")
    print("Carpeta: %s" % RAIZ)
    print("URL: %s" % url)
    print("Cierre esta ventana o pulse Ctrl+C para detener el servidor.\n")
    threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        servidor.server_close()


if __name__ == "__main__":
    main()
