from drivers.SignalGenerator.SignalGenerator import SignalGenerator
from transport.ScpiTransport import ScpiTransport

class KeysightN5182B(SignalGenerator):
    def __init__(self, scpi: ScpiTransport):
        self.scpi = scpi

    def reset(self):
        self.scpi.write("*RST")

    def set_frequency(self, hz: float):
        self.scpi.write(f"SOUR:FREQ {hz}")

    def set_power(self, dbm: float):
        self.scpi.write(f"SOUR:POW:POW {dbm}")

    def output_on(self):
        self.scpi.write("OUTP:STAT ON")

    def output_off(self):
        self.scpi.write("OUTP:STAT OFF")