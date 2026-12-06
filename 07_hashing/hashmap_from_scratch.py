#Hashmap - Dictionary"
 
#python have inbuild function for hash,
#but the output of function is not the same for every run,
#its give different output same input,because in dynamic algorithm.
#for thr same program the op of hash function is same,
#for the different program the op of hash function is different.



class HashMap:

    def __init__(self): 
        self.size=10
        self.hashList= [None] * self.size

    def GetIndex(self,key):
        return hash(key) % self.size
    
    def __setitem__(self, key, value):
        index = self.GetIndex(key)

        if self.hashList[index] is None:
            self.hashList[index]= [[key,value]]
        else:
            sublist=self.hashList[index]
            for pairs in sublist:
                 if pairs[0]==key:
                    pairs[1]=value
                    return pairs[1]


            self.hashList[index].append([key,value])

    def __getitem__(self, key):
        index = self.GetIndex(key)

        if self.hashList[index]:
            sublist=self.hashList[index]
            for pairs in sublist:
                if pairs[0]==key:
                    return pairs[1]
        
        return "Key not found"
        
    def __delitem__(self, key):
        index = self.GetIndex(key)

        if self.hashList[index]:
                    sublist=self.hashList[index]
                    for i,pairs in enumerate(sublist):
                        if pairs[0] == key:
                            del sublist[i]
                        
        return "key not found"


        
        
dictionary= HashMap()
dictionary["name"]="Dhanesh"
dictionary["age"]=21
dictionary["name"]="Dhanesh"
print(dictionary["name"])
print(dictionary["phone"])