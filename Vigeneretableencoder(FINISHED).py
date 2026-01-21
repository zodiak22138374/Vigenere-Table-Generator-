import os
from itertools import groupby
#Variables
alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
Line = []
Line2 = []
Fulltable = []
Flag= 0
plain_text = []
key = list(input("input key").upper())
key_word = list(input("input keyword").upper())
rawplaintext = list(input("input mesage").upper())
for i in rawplaintext:
    if i in alphabet:
        plain_text.append(i)
    else:
        pass


def table(x): #makes table
    Line = x + alphabet
    for i in Line:
        if i not in Line2:
            Line2.append(i)
        else:
            pass
    for i in range(0,26):
        Fulltable.append(Line2.copy())
        Line2.append(Line2.pop(0))
    for i in Fulltable:
        for j in i:
            print(j, end=" ")
        print()
def encryption(txt): #encryption process
    counter = -1
    Encryptedline = []
    rowindex = 0
    rowcolumn = 0
    for i in txt:
        if i != '' or ' ' and counter < len(plain_text):
            counter = counter + 1 #starts incrementing through each list acting as the index
            key_word.append(key_word[counter])
            currentkeyword = key_word[counter]
            currentplaintext = plain_text[counter]
            for i in range(0,26): # searching for correct row (first row)
                rowletter = Fulltable[i][0]
                if rowletter == currentplaintext:
                    rowindex = rowindex + i
                else:
                    pass
                for i in Fulltable[0]:
                    if i == currentkeyword:
                        columnindex = Fulltable[0].index(i)
        Encryptedline.append(Fulltable[rowindex][columnindex])
        rowindex = rowindex - rowindex #resets the rowindex to 0 so the row indexes do not add up
        rowcolumn = rowcolumn - rowcolumn # resets the columnindex to 0 so the column indexes do not add upp
    else:
        pass
    print(f'encrypted= {Encryptedline}')
table(key)
encryption(plain_text)

