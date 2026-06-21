#multiplication table from 1 to 50 printinting numbers divisible by 4 bt not divisible by 8

for i in range(1,51):
    for j in range(1,51 ):
        if i % 4 == 0 and i % 8!=0:
         print(i, end = '\t')

        

