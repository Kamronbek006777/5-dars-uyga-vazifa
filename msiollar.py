

from threading import Thread

def butunson(n):
    s = 0
    for i in range(n):
        s += i
    print(s)

th = Thread(target=butunson, args=(108,))
th.start()
th.join()




def kattaharf(values):
    
    result = []
    
    for i in ismlar:
        result.append(i.capitalize())
    print(result)

ismlar = ['kamron', 'jeri', 'sonia', 'jeki']

th = Thread(target=kattaharf, args=(ismlar,))
th.start()
th.join()





def baho(values):
    
    result = []
    
    for i in baho:
        if i > 75:
            result.append(i)
    print(result)

baho = [32,43,53,25,37,86,56,54,86,95]

th = Thread(target=baho, args=(baho,))
th.start()
th.join()
  