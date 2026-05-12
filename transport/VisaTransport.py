# if the instrument support VISA

import pyvisa
from transport.base import Transport


class VisaTransport(Transport):
    def __init__(self, resouce_name: str):
        self.resource_name = self.resource_name
        self.rm = None
        self.inst = None
        
        
    def open(self) -> None:
        self.rm = pyvisa.ResourceManager()
        self.inst = self.rm.open_resource(self.resource_name)
        
    def close(self) -> None:
        if self.inst is not None:
            self.inst.close()
            self.inst = None
        if self.rm is not None:
            self.rm.close()
            self.rm = None
            
    def write(self, data: bytes) -> None:
        self.inst.write_raw(data)
        
    def read(self, size=None) -> bytes:
        if size is None:
            return self.inst.read_raw()
        return self.inst.read_bytes(size)
    
    def query(self, data: bytes) -> bytes:
        self.write(data)
        return self.read()
    
    
