import json
def L(*ws): return [dict(w=w,r=r,t=t) for (t,w,r) in ws]
B=[
 dict(end=2.70,lines=[L((0.00,'come','s'),(0.16,'with','s'),(0.28,'me','s')),L((0.40,'to','s'),(0.56,'stay','s'),(0.72,'at','s'),(0.82,'the','s')),L((0.92,"Disney's",'e')),L((1.42,'BAY','B'),(1.56,'LAKE','B')),L((1.90,'TOWER','B'))]),
 dict(end=5.08,lines=[L((2.76,'this','s'),(2.86,'is','s'),(2.98,'a','s'),(3.10,'three','s')),L((3.28,'BEDROOM','B')),L((3.62,'villa','e')),L((3.88,'with','s'),(4.08,'a','s'),(4.20,'theme','s'),(4.34,'park','s')),L((4.54,'VIEW','B'))]),
 dict(end=6.88,lines=[L((5.14,'look','s'),(5.22,'at','s'),(5.32,'these','s')),L((5.44,'floor-to-','e')),L((5.92,'ceiling','e')),L((6.08,'WINDOWS','B'))]),
 dict(end=8.10,lines=[L((6.92,'a','s')),L((6.98,'KING','B')),L((7.16,'bedroom','e'))]),
 dict(end=10.12,lines=[L((8.14,'plus','s'),(8.34,'a','s'),(8.56,'couple','s'),(8.68,'more','s')),L((8.86,'BEDROOMS','B')),L((9.26,'for','s'),(9.48,'the','s'),(9.60,'whole','s')),L((9.74,'crew','e'))]),
 dict(end=10.76,lines=[L((10.16,'guess','e')),L((10.34,'WHAT?','B'))]),
 dict(end=14.32,lines=[L((10.80,'this','s'),(10.90,'type','s'),(11.12,'of','s'),(11.20,'room','s')),L((11.38,'comes','s'),(11.58,'with','s'),(11.80,'a','s')),L((11.92,'full','e')),L((12.28,'KITCHEN','B')),L((12.58,'and','s'),(12.76,'a','s'),(12.86,'washer','s')),L((13.36,'and','s'),(13.48,'dryer','s'),(13.64,'as','s'),(13.86,'well','s'))]),
 dict(end=15.64,lines=[L((14.36,'the','s')),L((14.46,'BEST','B')),L((14.68,'part,','e')),L((15.00,'you','s'),(15.06,'may','s'),(15.20,'ask','s'))]),
 dict(end=17.02,lines=[L((15.68,'MAGIC','B')),L((15.96,'KINGDOM','B')),L((16.20,'is','s'),(16.40,'right','s')),L((16.58,'there','e X'))]),
 dict(end=18.10,lines=[L((17.08,'these','s'),(17.28,'villas','s'),(17.54,'are','s')),L((17.66,'HARD','B')),L((17.90,'to','e'),(18.04,'get','e'))]),
 dict(end=20.58,lines=[L((18.14,'so','s'),(18.26,'comment','s')),L((18.54,'QUOTE','B X')),L((18.98,'down','s'),(19.12,'below','s')),L((19.40,'and','s'),(19.58,"I'll",'s'),(19.72,'check','s'),(19.84,'your','s')),L((20.00,'dates','e')),L((20.16,'for','s'),(20.32,'free','s'))]),
 dict(end=23.42,lines=[L((20.64,'like','s'),(20.76,'the','s'),(20.92,'video','s')),L((21.22,'and','s'),(21.46,'follow','s'),(21.68,'me','s')),L((21.84,'for','s'),(22.00,'more','s')),L((22.14,'DISNEY','B')),L((22.50,'room','e'),(22.80,'tours','e'))]),
 dict(end=25.30,lines=[L((23.48,'have','s'),(23.62,'a','s')),L((23.74,'magical','e X')),L((24.00,'DAY!','B'))]),
]
json.dump(B,open('blocks.json','w'),indent=0)
