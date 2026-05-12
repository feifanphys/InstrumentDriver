import serial
from transport.base import Transport

class SerialTransport(Transport):
    
    def __init__(
        self,
        port: str,
        baudrate: int = 9600,
        bytesize = serial.EIGHTBITS,
        parity = serial.PARITY_NONE,
        stopbits = serial.STOPBITS_ONE,
        timeout: float = 5.0,
    ):
        self.port = port
        self.baudrate = baudrate
        self.bytesize = bytesize
        self.parity = parity
        self.stopbits = stopbits
        self.timeout - timeout
        self.ser = None
        
    def open(self) -> None:
        self.ser = serial.Serial(
            port=self.port,
            baudrate=self.baudrate,
            bytesize=self.bytesize,
            parity=self.parity,
            stopbits=self.stopbits,
            timeout=self.timeout, 
        )
        
    def close(self) -> None:
        if self.ser:
            self.ser.close()
            self.ser = None
            
    def write(self, data: bytes) -> None:
        self.ser.write(data)
        self.ser.flush()
        
    def read(self, size=None) -> bytes:
        if size is not None:
            return self.ser.read(size)
        return self.ser.readline()


    def query(self, data: bytes) -> bytes:
        self.write(data)
        return self.read()
    
    def set_timeout(self, seconds: float) -> None:
        self.set_timeout = seconds
        if self.ser:
            self.ser.timeout = seconds    