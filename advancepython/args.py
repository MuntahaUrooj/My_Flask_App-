# def name(a,b,c,d):
    # print(a,b,c,d)
# name("ali","bali","lali","dali","kali") #  jitny parameters otny name hona chaye isko asan krny k liye args h  

# ARGS
def funcarg(Staionary,*args):
    print(Staionary)
    for items in args:
        print(items)

list =("pen", "pencil",'ruber','sharpner',"scale","bag")  
Staionary=("this list of the staionary items")

funcarg(Staionary,list)     