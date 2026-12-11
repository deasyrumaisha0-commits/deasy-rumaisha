nilai_hari_1 = {"Mady":8, "Roger":5, "Paul":5, "Lucy":7}
nilai_susulan={"Ken":8, "Andre":7, "Smith":6}
nilai_hari_1.update(nilai_susulan)
nilai_hari_1["Roger"]=8
nilai_hari_1["Paul"]=8
nilai_hari_1["Smith"]=8

for nama, nilai in nilai_hari_1.items():
    if nilai >= 8:
        print(f"{nama} : {nilai}")
