import socket

HOST = "0.0.0.0"
PORT = 5000

BODY = "<h1>Hello World!</h1><p>Nyers socket szerver fut.</p>"
BODY_BYTES = BODY.encode("utf-8")

RESPONSE = (
    "HTTP/1.1 200 OK\r\n"
    "Content-Type: text/html; charset=utf-8\r\n"
    f"Content-Length: {len(BODY_BYTES)}\r\n"
    "Connection: close\r\n"
    "\r\n"
).encode("utf-8") + BODY_BYTES

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
  # Gyors újraindítás engedélyezése, ha a port még "TIME_WAIT" állapotban van
  server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
  server.bind((HOST, PORT))
  server.listen()
  print(f"Figyelek a http://{HOST}:{PORT} címen...")

  while True:
    conn, addr = server.accept()
    with conn:
      # Beolvasunk egy adagnyi HTTP kérést a kliensől
      request_data = conn.recv(4096)
      if not request_data:
        continue
      conn.sendall(RESPONSE)