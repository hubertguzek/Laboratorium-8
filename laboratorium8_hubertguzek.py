# Zadanie 1
print("Zadanie 1")
print("Wykres nr.1")
import matplotlib.pyplot as plt
kategorie = ['Telefony', 'Laptopy', 'Tablety', 'Zegarki']
wartosci = [20, 15, 30, 25]
plt.bar(kategorie, wartosci)
plt.title('Sprzedaż produktów')
plt.xlabel('Kategorie produktów')
plt.ylabel('Liczba sprzedanych produktów')
plt.show()
print()

# Zadanie 2
print("Zadanie 2")
print("Wykres nr.2")
import matplotlib.pyplot as plt
kategorie = ['Telefony', 'Laptopy', 'Tablety', 'Zegarki']
udzial = [20, 15, 30, 25]
plt.pie(
    udzial,
    labels=kategorie,
    autopct='%1.f%%',
    startangle=90,
    colors=['skyblue', 'lightgreen', 'lightcoral', 'gold']
)
plt.title('Udział kategorii w sprzedaży')
plt.show()
print()

# Zadanie 3
print("Zadanie 3")
print("Wykres nr.3")
import matplotlib.pyplot as plt
czas = [1, 2, 3, 4, 5, 6, 7]
predkosc = [20, 35, 40, 50, 45, 60, 70]
plt.scatter(czas, predkosc)
plt.title('Prędkość pojazdu w czasie')
plt.xlabel('Czas (s)')
plt.ylabel('Prędkość (km/h)')
plt.show()
print()

# Zadanie 4
print("Zadanie 4")
import numpy as np
lista = [128, 64, 32, 16, 8, 4, 2, 1]
wagi = np.array(lista)
liczba_bin = np.random.randint(0, 2, size=8)
def wartosc_liczby_bin():
    wynik = np.sum(wagi * liczba_bin)
    return wynik
print("Wagi:", wagi)
print("Liczba binarna:", liczba_bin)
print("Wartość dziesiętna:", wartosc_liczby_bin())
print()

# Zadanie 5
print("Zadanie 5")
import numpy as np
tab4_2d = np.random.randint(1, 51, size=(5, 5))
print("Macierz:")
print(tab4_2d)
print("Największy element:", tab4_2d.max())
print("Najmniejszy element:", tab4_2d.min())
print("Maksimum w wierszach:")
print(tab4_2d.max(axis=1))
print("Maksimum w kolumnach:")
print(tab4_2d.max(axis=0))
print("Suma wierszy:")
print(tab4_2d.sum(axis=1))
print()

# Zadanie 6
print("Zadanie 6")
import numpy as np
tab_A = np.zeros((3, 3))
tab_A[2, :] = 1
print("A:")
print(tab_A)
tab_B = np.zeros((3, 3))
tab_B[1, 1] = 1
print("B:")
print(tab_B)
tab_C = np.zeros((3, 3))
tab_C[1:3, :] = 1
print("C:")
print(tab_C)
tab_D = np.zeros((3, 3))
tab_D[0:2, 0] = 1
tab_D[0:2, 2] = 1
print("D:")
print(tab_D)
tab_E = np.zeros((3, 3))
tab_E[1:3, 1:3] = 1
print("E:")
print(tab_E)
print()

# Zadanie 7
print("Zadanie 7")
import numpy as np
macierz = np.zeros((5, 5), dtype=int)
macierz[0, :] = 1
macierz[4, :] = 1
macierz[:, 0] = 1
macierz[:, 4] = 1
print("Macierz z jedynkami na brzegach:")
print(macierz)
def zamiana(macierz):
    return 1 - macierz
nowa_macierz = zamiana(macierz)
print("Macierz po zamianie:")
print(nowa_macierz)
print()

# Zadanie 8
print("Zadanie 8")
import numpy as np
macierz = np.random.randint(0, 51, size=(5, 5))
print("Macierz:")
print(macierz)
warunek = macierz > 20
wieksze = macierz[warunek]
print("Elementy większe niż 20:")
print(wieksze)
liczba = np.count_nonzero(warunek)
print("Liczba elementów większych niż 20:", liczba)
srednia = macierz.mean()
print("Średnia całej tablicy:", srednia)