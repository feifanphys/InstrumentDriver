from drivers.SignalGenerator.SignalGenerator import SignalGenerator
from transport.ScpiTransport import ScpiTransport


class KeysightN5182B(SignalGenerator):
    def __init__(self, scpi: ScpiTransport):
        self.scpi = scpi

    def reset(self):
        self.scpi.write("*RST")

    def set_frequency(self, hz: float):
        self.scpi.write(f"FREQ {hz}")

    def set_power(self, dbm: float):
        self.scpi.write(f"POW {dbm}DBM")

    def output_on(self):
        self.scpi.write("OUTP ON")

    def output_off(self):
        self.scpi.write("OUTP OFF")
        
        
class KeysightN5182BMock(ScpiTransport):
    def __init__(self):
        self.command_log = []
        self.frequency_hz = 1e9
        self.power_dbm = 0.0
        self.output_enabled = False
        self.idn = "Keysight Technologies,N5182B,MY12345678,A.01.00"

    def write(self, cmd: str):
        cmd = cmd.strip()
        self.command_log.append(("write", cmd))
        self._handle_write(cmd)

    def query(self, cmd: str) -> str:
        cmd = cmd.strip()
        self.command_log.append(("query", cmd))
        return self._handle_query(cmd)
    
    def read(self, size=None) -> str:
        return "***"

    def _handle_write(self, cmd: str):
        if cmd == "*RST":
            self.frequency_hz = 1e9
            self.power_dbm = 0.0
            self.output_enabled = False
            return

        if cmd.startswith("FREQ "):
            value = cmd[len("FREQ "):].strip()
            self.frequency_hz = float(value)
            return

        if cmd.startswith("POW "):
            value = cmd[len("POW "):].strip()
            if value.upper().endswith("DBM"):
                value = value[:-3].strip()
            self.power_dbm = float(value)
            return

        if cmd == "OUTP ON":
            self.output_enabled = True
            return

        if cmd == "OUTP OFF":
            self.output_enabled = False
            return

        raise ValueError(f"Unsupported SCPI command: {cmd}")

    def _handle_query(self, cmd: str) -> str:
        if cmd == "*IDN?":
            return self.idn

        if cmd == "FREQ?":
            return str(self.frequency_hz)

        if cmd == "POW?":
            return str(self.power_dbm)

        if cmd == "OUTP?":
            return "1" if self.output_enabled else "0"

        raise ValueError(f"Unsupported SCPI query: {cmd}")

    def dump_log(self):
        for kind, cmd in self.command_log:
            print(f"{kind.upper():5s}  {cmd}")