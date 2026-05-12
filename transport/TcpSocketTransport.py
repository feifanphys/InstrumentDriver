import socket
from transport.base import Transport

class TcpSocketTransport(Transport):
    
    def __init__(self, host: str, port: int = 5000):
        self.host = host
        self.port = port
        self.sock = None
        self.timeout = 0.5
        
    def open(self) -> None:
        self.sock = socket.create_connection((self.host, self.port), timeout=self.timeout)
        self.sock.settimeout(self.timeout)
        
    def close(self) -> None:
        if self.sock:
            self.sock.close()
            self.sock = None
            
    def write(self, data: bytes) -> None:
        self.sock.sendall(data)
        
    def read(self, size=None) -> bytes:
        if size is not None:
            return self.sock.recv(size)
        
        chunks = []
        while True:
            chunk = self.sock.recv(4096)
            if not chunk:
                break
            chunks.append(chunk)
            if chunk.endswith(b'\n'):
                break
        return b''.join(chunks)
    
    def query(self, data: bytes) -> bytes:
        self.write(data)
        return self.read()
    
    def set_timeout(self, seconds: float) -> None:
        self.timeout = seconds
        if self.sock:
            self.sock.settimeout(seconds)
            
            
        