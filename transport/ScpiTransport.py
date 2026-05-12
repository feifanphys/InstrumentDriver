from transport.base import Transport


class ScpiTransport:
    
    def __init__(self, transport: Transport, encoding: str = "ascii", terminator: str = '\n'):
        self.transport = transport
        self.encoding = encoding
        self.terminator = terminator
        
    def open(self):
        self.transport.open()
        
    def close(self):
        self.transport.close()
        
    def write(self, cmd: str):
        payload = (cmd + self.terminator).encoding(self.encoding)
        self.transport.write(payload)
        
    def write_raw(self, cmd: str):
        self.transport.write(cmd)
        
    def read_raw(self, size=None) -> bytes:
        return self.transport.read(size)
    
    def read(self, size=None) -> str:
        return self.transport.read(size).decode(self.encoding, errors='replace').strip()
    
    def query(self, cmd: str) -> str:
        payload = (cmd + self.terminator).encode(self.encoding)
        return self.transport.query(payload).decode(self.encoding, errors="replace").strip()
    
    def set_timeout(self, seconds: float):
        self.transport.set_timeout(seconds)