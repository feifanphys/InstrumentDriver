from drivers.SignalGenerator.KeysightN5182B import KeysightN5182B, KeysightN5182BMock


mock_scpi = KeysightN5182BMock()
siggen = KeysightN5182B(mock_scpi)

siggen.reset()
siggen.set_frequency(2.45e9)
siggen.set_power(-10.5)
siggen.output_on()

print("IDN:", mock_scpi.query("*IDN?"))
print("Freq:", mock_scpi.query("FREQ?"))
print("Power:", mock_scpi.query("POW?"))
print("Output:", mock_scpi.query("OUTP?"))

print("\nCommand log:")
mock_scpi.dump_log()