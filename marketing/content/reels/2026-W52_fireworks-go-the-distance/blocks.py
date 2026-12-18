import json
def L(*ws): return [dict(w=w,r=r,t=t) for (t,w,r) in ws]
B=[
 dict(end=3.30,lines=[L((0.00,'i','s'),(0.38,'will','s')),L((0.72,'beat','B')),L((1.26,'the','s'),(2.04,'odds','e'))]),
 dict(end=5.95,lines=[L((3.50,'i','s'),(3.98,'can','s'),(4.22,'go','s'),(4.82,'the','s')),L((5.06,'distance','e'))]),
 dict(end=8.90,lines=[L((6.08,'i','s'),(6.34,'will','s')),L((6.52,'face','B')),L((7.00,'the','s'),(7.46,'world','e'))]),
 dict(end=11.45,lines=[L((9.10,'fearless,','B')),L((10.00,'proud','s'),(10.32,'and','s')),L((10.66,'strong','e'))]),
 dict(end=14.55,lines=[L((11.62,'i','s'),(11.86,'will','s')),L((12.04,'please','B')),L((12.56,'the','s'),(13.02,'gods','e'))]),
 dict(end=17.10,lines=[L((14.70,'i','s'),(15.16,'can','s'),(15.52,'go','s'),(15.92,'the','s')),L((16.18,'distance','B'))]),
 dict(end=20.40,lines=[L((17.22,'till','s'),(17.38,'i','s'),(18.06,'find','s'),(18.48,'my','s')),L((18.94,"hero's",'B')),L((19.84,'welcome','e'))]),
 dict(end=30.75,lines=[L((20.50,'right','s'),(21.50,'where','s'),(23.00,'i','s')),L((25.00,'belong','e X'))]),
]
json.dump(B,open('blocks.json','w'),indent=0)
