voted={}

def voter(name):
    if voted.get(name):
        print("kick them out")

    else:
        voted[name]=True
        print("let them vote")

voter('tom')