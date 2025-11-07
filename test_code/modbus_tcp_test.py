from pyModbusTCP.client import ModbusClient

try:
    c = ModbusClient(host='localhost', port=8000, unit_id=0x01)
    
    if c.is_open:
        print('open')
        
except Exception as e:
    print(e)

regs = c.read_holding_registers(0,0x1)

if regs:
    print(regs)
else:
    print(regs)
    
if c.is_open:
    print('open')

if c.write_single_register(0, 0x1000):
    print('g')
else:
    print('f')
