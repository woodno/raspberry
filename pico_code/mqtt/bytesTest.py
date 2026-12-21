#What is a byte literal
#You can see here...
#https://share.google/aimode/soFiZKbcdVgiLSFGv
msg = b'50'
print (msg)
print(msg[0])
print(msg[1])

print (int(msg))
#Uncomment the next line to show
#that msg is not a string
#print (msg + 'text')
#Uncomment the following line to
#show msg is not an int but a byte
#print (3 + msg)

#This says interpret the byte literal into a number
#num = int (msg)
#print (num + 2)
#This tells the interpreter to take the byte literal and turn it into
#a normal string.  This will work so long as you are not using
#complex characters like chinese script
numStr = msg.decode("utf-8")

print (numStr)

