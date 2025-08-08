jabber=open("Jabberwocky.txt","r",encoding="utf-8")
#be specific about the encoding you use
#if the encoding is platform dependant always explicitly specify the encoding.
for line in jabber:
    print(line.strip())
    #rstrip(),lstrip()

jabber.close()    