import json
import random
random.seed(33) # for reproducibility
# open adj list and local conditions
print("Opening n.json and adjList.json and localConditions.json.....")
try:
    with open('n.json', 'r') as file:
        n = json.load(file)
except FileNotFoundError:
    print("Error: 'n.json' not found.")
except json.JSONDecodeError:
    print("Error: Invalid JSON format in 'n.json'.")
    
try:
    with open('localConditionals.json', 'r') as file:
        data_dict = json.load(file)
    #print(data_dict)
    # print(data_dict["+d+b+c"])
except FileNotFoundError:
    print("Error: 'localConditionals.json' not found.")
except json.JSONDecodeError:
    print("Error: Invalid JSON format in 'localConditionals.json'.")

try:
    with open('adjList.json', 'r') as file:
        adj_dict = json.load(file)
    #print(adj_dict)
    #print("children of 'a' is " + adj_dict["outgoing"]["a"])
    #print("parent of 'a' is " + adj_dict["incoming"]["a"])

except FileNotFoundError:
    print("Error: 'adjList.json' not found.")
except json.JSONDecodeError:
    print("Error: Invalid JSON format in 'adjList.json'.")
print("Success! Checking if all local probabilites needed were given...")
# validate adjacency list
def findLocalProbabilities():
    # based on given adjacency list, sees if we have all the needed local probabilites
    results = []
    signs = ['+', '-'] 
    
    for key, value in adj_dict["incoming"].items():
        children = value
        for i in range(2 ** len(children)):
            combo = []
            for j in range(len(children)):
                sign = signs[(i >> j) & 1]
                combo.append(f"{sign}{children[j]}")
            results.append(f"+{key}{''.join(combo)}")

    for item in results:
        try:
            temp = data_dict[item]
        except KeyError:
            print("ERROR: Missing local probability: P(", item[0:2], "| ", item[2:], ")")
            return
    print("all good!")
    return results

def gibbsRound(lst): 
    # print(lst)
    for i in range(len(lst)):         # one round
        pos = 1
        neg = 1
        pquery = ""
        nquery = ""
        temp = lst[i][-1]
        
        posList = list(lst)
        posList[i] = "+" + temp
        negList = list(lst)
        negList[i] = "-" + temp
        #print(posList)
        #print(negList)
        for j in range(len(lst)): # finding everyones parents
            #print(lst[j][-1], end = "")
            x = posList[j]
            y = negList[j]
            parents = adj_dict["incoming"][lst[j][-1]]
            #print("'s parents: ")
            for vtx in parents: # for each parent
                x += "".join(signedvtx for signedvtx in posList if vtx in signedvtx)
                y += "".join(signedvtx for signedvtx in negList if vtx in signedvtx)
            if x[0] == '-':
                x = '+' + x[1:]
                pos*=(1- data_dict[x])
            else: pos*=(data_dict[x])
            if y[0] == '-':
                y = '+' + y[1:]
                neg*=(1- data_dict[y])
            else: neg*=(data_dict[y])
            
        total = (pos)/(pos + neg) # we got prob of P(something | all others)
        #print (total)
        num = random.random()
        #print("our vtx of interest was ", lst[i], ". We calc prob of it is", total , "because rand gen was", num, "we changed list to")
        if (total > num):
            lst[i] = "+" + lst[i][-1]
        else:
            lst[i] = "-" + lst[i][-1]
    
    return lst

        # do thing on positive list
        # do thing on negative list
        # prob = pos / (pos + neg)


        
        
        # find p i| others = +i and others / +i and others + -i and others
        # for everything in there, look up in table and calculate probability
        # cal rand num gen between 0 and 1. if prob is < then positive else negative. Make change at that index. 
    
print("Success! Running gibbsSampling for n = ", n, " trials (you can change this)...")
def gibbsSampling(k):
    n = 0
    lst = []
    for i in adj_dict["outgoing"]:
        n+= 1
        temp = ""
        temp += random.choice(['+', '-']) + i
        lst.append(temp) # just to start off
        
    result = []
    for i in range(k):
        result.append(list(gibbsRound(lst)))
    return result
result = gibbsSampling(n)
print("Success! Found: ")
def unpack():
    for key in adj_dict["incoming"]:
        count = sum(1 for vecs in result if ('+'+key) in vecs)
        print ("P(+", key ,") is approx", count/n)

unpack()