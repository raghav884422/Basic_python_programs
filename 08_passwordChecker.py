password ="Ragahv@112233"
length = len(password)
if length<=6:
    strenth = "weak"
elif length<=10:
    strenth="medium"
else:
    strenth="Strong"
print(strenth)