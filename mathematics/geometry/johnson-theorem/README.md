# Johnson teoremi

![Johnson teoremi](output/johnson-theorem.png)

## Problem

Aynı $R$ yarıçaplı üç çember tek bir $H$ noktasından geçiyor. Çemberler ikişer ikişer kesişiyor; $H$ dışındaki üç kesişim noktası $A$, $B$, $C$ olsun. $ABC$ üçgeninin çevrel çemberinin yarıçapı nedir?

Cevap: yine $R$.

## Çözüm

1. $H$ başlangıç noktası olsun. Merkezler $H$'ye $R$ uzaklıktadır: $|O_1| = |O_2| = |O_3| = R$.
2. $i$. ve $j$. çemberin ikinci kesişim noktası $X$ için $HO_i$, $O_iX$, $XO_j$, $O_jH$ kenarlarının hepsi $R$'dir. $HO_iXO_j$ bir eşkenar dörtgendir, bu yüzden $X = O_i + O_j$:

$$A = O_1 + O_2, \qquad B = O_2 + O_3, \qquad C = O_3 + O_1$$

3. $S = O_1 + O_2 + O_3$ alınırsa

$$A = S - O_3, \qquad B = S - O_1, \qquad C = S - O_2$$

4. $x \mapsto S - x$ dönüşümü $S/2$ noktasına göre nokta yansımasıdır ve uzunlukları korur. $ABC$ üçgeni $O_1O_2O_3$ üçgeninin bu yansımasıdır. $O_1O_2O_3$'ün çevrel çemberi $H$ merkezli ve $R$ yarıçaplı olduğundan $ABC$'nin çevrel çemberi $S$ merkezli ve $R$ yarıçaplıdır:

$$|A - S| = |B - S| = |C - S| = R$$

## Sayısal kontrol

`solve.py` merkezleri simetrik olmayan açılara (100°, 205°, 310°) yerleştirir, $A$, $B$, $C$'yi bulur ve çevrel çemberi genel formülle hesaplar:

```
R      = 1.0
R4     = 1.000000000000000
fark   = 1.11e-16
S      = [-0.43716836 -0.20385495],  O1+O2+O3 = [-0.43716836 -0.20385495]
```

Animasyonda üçüncü merkez döner; dördüncü çemberin yarıçapı her karede $R$ kalır.

![Animasyon](output/johnson-theorem.gif)

## Çalıştırma

```
python solve.py            # PNG ve GIF
python solve.py --no-gif   # yalnızca PNG
```

## Kaynak

R. A. Johnson, "A Circle Theorem", *The American Mathematical Monthly* 23 (1916), 161–162.

---

**English.** Three circles of equal radius $R$ pass through one point $H$. The circle through their three other pairwise intersections also has radius $R$. With $H$ at the origin the intersections are $O_i + O_j$, which is a point reflection of the triangle of centers. `solve.py` draws the figure and checks the radius numerically.
