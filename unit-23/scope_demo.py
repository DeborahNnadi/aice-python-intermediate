f = 500
def scope():
    global f 
    f = 60 #this now modifies the global f
    print(f" Inside function: f = {f}")

scope()
print(f"Outside function: f = {f}")

