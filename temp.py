import sys
if len(sys.argv)==2:
  t = int(sys.argv[1])
  print("user input provided")

else:
  t = 50

print("the Tempetature is :", t)

if(t<15):
 print("COLD")
elif(15<=t<30):
  print("NORMAL")
else:
  print("HOT")

