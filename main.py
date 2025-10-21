def shutdown(n,):
    if n=="YES" or "yes":
        print("okay wait a moment")
    else:
        print("okay canceling shutdown progess")

def shutdown_2(y):
    if y=="NO" or "no":
        print("okay completing shut down progress")
    else:
        print("please shut down any extra applications before shutting you device down")


n=input("do you want to shut down you device?:")
shutdown(n)
y=input("do you have any apps open a the moment?:")
shutdown_2(y)

