# Modular Instrument Driver Framework

A modular, reusable Python framework for controlling laboratory instruments through SCPI-based interfaces with support for:

- Mock/simulated instruments
- Multiple transport backends (SCPI, VISA, TCP/IP, Serial, USB, GPIB)


The framework is designed around clean software engineering principles so that test scripts remain reusable even when hardware changes.

---

# Features

- Modular driver architecture
- Abstract instrument interfaces
- Transport abstraction layer
- SCPI protocol wrapper
- Mock instrument simulation support
- Hardware-independent test scripts
- Easily swappable instruments via dependency injection
- Extensible driver and transport system

---

# Project Structure

```text
InstrumentDriver
├── drivers
│   └── SignalGenerator
│       ├── __init__.py
│       ├── KeysightN5182B.py
│       ├── RohdeSMW200A.py
│       └── SignalGenerator.py
├── README.md
├── requirements.txt
└── transport
    ├── __init__.py
    ├── base.py
    ├── ScpiTransport.py
    ├── SerialTransport.py
    ├── TcpSocketTransport.py
    ├── UsbRawTransport.py
    └── VisaTransport.py


```

---

# Design Goals

The framework separates the system into layers:

```text
Test Script
    ↓
Instrument Driver
    ↓
SCPI Wrapper
    ↓
Transport Layer
    ↓
Hardware Interface
```

This architecture allows:
- hardware replacement with minimal code changes
- offline simulation and testing
- cleaner debugging
- reusable automation workflows

---


## Functional Based Instrument Drivers

Each instrument category is represented by an abstract interface.

Example instrument types:
- `SignalGenerator`
- `SpectrumAnalyzer`
- `Oscilloscope`

Example instruments:
- `KeysightN5182B`
- `RohdeSMW200A`
- `KeysightN9040B`

---

## Transport Layer

The transport layer abstracts communication mechanisms:
- VISA
- TCP/IP sockets
- Serial
- USB
- GPIB

The driver does not need to know which physical interface is used.

---

## Mock Simulation

The framework supports mock instruments for:
- offline development
- unit testing
- hardware-free debugging

The mock transport simulates:
- instrument state
- SCPI commands
- query responses
- command logging

---

# Example Usage

## Mock Instrument Example

```python
from drivers.SignalGenerator.KeysightN5182B import KeysightN5182B, KeysightN5182BMock

mock_scpi = KeysightN5182BMock()
siggen = KeysightN5182B(mock_scpi)

siggen.reset()
siggen.set_frequency(2.4e9)
siggen.set_power(-10)
siggen.output_on()

print("IDN:", mock_scpi.query("*IDN?"))
print("Freq:", mock_scpi.query("FREQ?"))
print("Power:", mock_scpi.query("POW?"))
print("Output:", mock_scpi.query("OUTP?"))

print("\nCommand log:")
mock_scpi.dump_log()
```

---


# Design Patterns

This project intentionally uses several software engineering patterns commonly used in scalable automation systems:

- Adapter Pattern
- Dependency Injection
- Interface Segregation
- Composition over Inheritance

---

# Future Improvements

- Adding instruments commonly used in my lab
- Async instrument communication
- Binary waveform transfer support
- Instrument capability discovery
- Measurement workflow helper
- Unit test
- Logging framework

---

# Why This Project Exists

Laboratory automation code often becomes tightly coupled to specific instrument models and communication methods. This project aims to create a maintainable and reusable architecture where:

- test scripts remain stable
- hardware can be swapped easily
- simulation/testing is straightforward
- drivers remain modular and extensible

---


# Requirements

Python 3.10+

Optional packages:
- pyvisa
- pyserial
- pyusb

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# License

MIT License

