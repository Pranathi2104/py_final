f=open("file.txt")
content=f.read()
if("twinkle" in content):
    print("twinckle is present")
else:
    print("twinckle is not present")

f.close()
