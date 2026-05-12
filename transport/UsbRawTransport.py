import usb.core
import usb.util

from transport.base import Transport

class UsbRawTransport(Transport):
    
    def __init__(self, vid: int, pid: int, out_ep: int, in_ep: int, timeout_ms: int = 5000):
        self.vid = vid
        self.pid = pid
        self.out_ep = out_ep
        self.in_ep = in_ep
        self.set_timeout_ms = timeout_ms
        self.dev = None
        
    def open(self) -> None:
        self.dev = usb.core.find(idVendor=self.vid, idProduct=self.pid)
        if self.dev is None:
            raise RuntimeError("USB device not found")
        self.dev.set_configuration()
        
        
    def close(self) -> None:
        self.dev = None
        
    def write(self, data: bytes) -> None:
        self.dev.write(self.out_ep, data, timeout=self.set_timeout_ms)
    
    def read(self, size=None) -> bytes:
        if size is None:
            size = 4096
        data = self.dev.read(self.in_ep, size, timeout=self.timeout_ms)
        return bytes(data)
    
    def query(self, data: bytes) -> bytes:
        self.write(data)
        return self.read()
    
    def set_timeout(self, seconds: float) -> None:
        self.set_timeout_ms = int(seconds * 1000)