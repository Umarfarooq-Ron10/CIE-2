import sys
if len(sys.argv)==6:
    name=sys.argv[1]
    m1=float(sys.argv[2])
    m2=float(sys.argv[3])
    m3=float(sys.argv[4])
    m4=float(sys.argv[5])
else:
    name="Umar"
    m1=50
    m2=60
    m3=75
    m4=60
print(f"Name:{name}")
print(f"Mark1:{m1}")
print(f"Mark2:{m2}")
print(f"Mark3:{m3}")
print(f"Mark4:{m4}")
