from collections import namedtuple

#Define the namedtuple

Decorder = namedtuple ("Decorder", ["name", "signal_strength", "channels"])

#Create instances
dstv = Decorder("DSTV", "92%", 210)
startimes = Decorder("Startimes", "67%", 90)

#Access by name
print(dstv.channels)
print(startimes.signal_strength)

#Access by index
print(dstv[1])
print(startimes[-1])

