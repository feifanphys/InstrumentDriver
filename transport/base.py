from abc import ABC, abstractmethod
from typing import Optional

class Transport(ABC):
    @abstractmethod
    def open(self) -> None:
        pass
    
    @abstractmethod
    def close(self) -> None:
        pass
    
    @abstractmethod
    def write(self, data: bytes) -> None:
        pass
    
    @abstractmethod
    def read(self, size: Optional[int] = None) -> bytes:
        pass
    
    @abstractmethod
    def query(self, data: bytes) -> bytes:
        pass
    
    @abstractmethod
    def set_timeout(self, seconds: float) -> None:
        pass