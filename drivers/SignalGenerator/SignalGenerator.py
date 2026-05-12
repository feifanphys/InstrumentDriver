from abc import ABC, abstractmethod

class SignalGenerator(ABC):
    
    @abstractmethod
    def reset(self):
        pass
    
    @abstractmethod
    def set_frequency(self, hz: float):
        pass
    
    @abstractmethod
    def set_power(self, dbm: float):
        pass
    
    @abstractmethod
    def output_on(self):
        pass
    
    @abstractmethod
    def output_off(self):
        pass