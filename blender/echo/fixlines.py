"""start every cut just before the sound really starts (measured), without moving the words"""
import json
A={('m1',10.96):10.84,('m1',13.36):13.28,('m1',17.14):17.08,('m1',18.96):18.87,('m1',20.88):20.83,('m1',22.96):22.91,('m1',26.68):26.63,('m1',8.58):8.51,('m1',3.72):3.68,('m2',9.98):9.70,('m2',12.98):12.90,('m2',15.14):15.03,('m2',18.63):18.50,('m2',20.49):20.42,('e1',6.36):6.16,('b1',2.44):2.18}
L=json.load(open('lines.json'));o=[]
for f,a,b,s,k,p in L:
    n=A.pop((f,a),a);o.append([f,n,b,round(s-(a-n)/k,3),k,p])
assert not A,A
json.dump(o,open('lines2.json','w'));print(o)
