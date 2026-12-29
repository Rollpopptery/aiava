"""The link to the page, with nothing to install. Start your driver, then open index.html?driver=ws://localhost:8422
   aiava = Aiava(); aiava.send(do="say", text="[Warm] Hello."); for r in aiava.reports(): print(r)"""
import base64, hashlib, json, queue, socket, struct, threading
class Aiava:
    def __init__(s, port=8422):
        s.inbox, s.page, s.lock, s.open = queue.Queue(), None, threading.Lock(), threading.Event()
        s.door = socket.create_server(('127.0.0.1', port)); threading.Thread(target=s._wait, daemon=True).start()
    def _wait(s):
        while True: c, _ = s.door.accept(); threading.Thread(target=s._page, args=(c,), daemon=True).start()
    def _page(s, c):
        c.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1); f = c.makefile('rb'); head = {}
        for l in iter(f.readline, b'\r\n'):
            if not l: return
            if b':' in l: k, v = l.decode('latin1').split(':', 1); head[k.lower()] = v.strip()
        o = head.get('origin', 'null')
        if 'sec-websocket-key' not in head or o not in ('null', 'file://') and not o.startswith(('http://localhost', 'http://127.0.0.1')): return c.close()      # other web pages have no business here
        c.sendall(b'HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: ' + base64.b64encode(hashlib.sha1((head['sec-websocket-key'] + '258EAFA5-E914-47DA-95CA-C5AB0DC85B11').encode()).digest()) + b'\r\n\r\n'); s.page = c; s.open.set(); whole = b''
        try:
            while True:
                a, b = f.read(2); n = b & 127; n = struct.unpack('>H', f.read(2))[0] if n == 126 else struct.unpack('>Q', f.read(8))[0] if n == 127 else n; m = f.read(4); d = bytes(x ^ m[i % 4] for i, x in enumerate(f.read(n)))
                if a & 15 == 8: break
                if a & 15 == 9: s._put(c, 10, d)
                elif a & 15 < 3:
                    whole += d
                    if a & 128: s.inbox.put(json.loads(whole)); whole = b''
        except (OSError, ValueError): pass
        if s.page is c: s.page = None; s.open.clear(); s.inbox.put(dict(report='gone'))
    def _put(s, c, kind, d):
        n = len(d)
        with s.lock: c.sendall(bytes([128 | kind]) + (bytes([n]) if n < 126 else struct.pack('>BH', 126, n) if n < 65536 else struct.pack('>BQ', 127, n)) + d)
    def send(s, **message):
        """Waits for the page if it is not open yet."""
        s.open.wait(); s._put(s.page, 1, json.dumps(message).encode())
    def reports(s):
        """Everything it tells: answers to your messages, and what really happened."""
        while True: yield s.inbox.get()
