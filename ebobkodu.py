"""Bu kod, verilen mesafeler listesindeki sayıların en büyük ortak bölenini (EBOB) hesaplar."""
from math import gcd # EBOB hesaplamak için gerekli modül
from functools import reduce # EBOB'u tüm liste için hesaplamak için gerekli modül
# Örnek mesafeler
mesafeler =[896, 520, 168, 888]
# Tüm mesafelerin ortak EBOB'u
ebob = reduce(gcd, mesafeler) # 

print(f"Tüm mesafelerin ortak EBOB'u: {ebob}")
