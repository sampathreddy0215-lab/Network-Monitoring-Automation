from pysnmp.hlapi import *

device_ip = "10.1.1.1"
community = "public"

iterator = getCmd(
    SnmpEngine(),
    CommunityData(community),
    UdpTransportTarget((device_ip, 161)),
    ContextData(),
    ObjectType(ObjectIdentity('1.3.6.1.2.1.1.3.0'))
)

errorIndication, errorStatus, errorIndex, varBinds = next(iterator)

if not errorIndication and not errorStatus:
    for varBind in varBinds:
        print(varBind)
else:
    print("SNMP query failed")
