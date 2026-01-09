from datetime import datetime 
name = input("select your name")
print(
          str(datetime.now().year)+
      ":"+str(datetime.now().month)+
      ":"+str(datetime.now().day)+
      "-"+str(datetime.now().hour)+
      ":"+str(datetime.now().minute)+
      ":"+str(datetime.now().second)+
      " - Hello, " + name + "!")
