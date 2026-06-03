def match_words(word):
        
        ctr = 0
        lst = []
        for i in word:
                if len(i)>1 and i[0]==i[-1]:
                        ctr = ctr+1
                        lst.append(i)
        print("List of words with same first and last character",lst)
        return ctr
count = match_words(["abc","cbc","121","xyz","aba"])
print("number of words having the first and last charcter same : ",count)

