import heapq
import json
import os

FAYL = "yollar.json"


class Xarita:
    def __init__(self):
        self.yollar = {}  # {"Nukus": {"Xojayli": 20}}
        self.yuklash()

    def yuklash(self):
        if os.path.exists(FAYL):
            with open(FAYL, "r", encoding="utf-8") as f:
                self.yollar = json.load(f)

    def saqlash(self):
        with open(FAYL, "w", encoding="utf-8") as f:
            json.dump(self.yollar, f, ensure_ascii=False, indent=4)

    def yol_qoshish(self, a, b, km):
        # yo'l ikki tomonlama
        self.yollar.setdefault(a, {})[b] = km
        self.yollar.setdefault(b, {})[a] = km
        self.saqlash()

    def yol_ochirish(self, a, b):
        if b not in self.yollar.get(a, {}):
            return False
        del self.yollar[a][b]
        del self.yollar[b][a]
        self.saqlash()
        return True

    def marshrut_topish(self, boshi, oxiri):
        # Dijkstra algoritmi: eng qisqa yo'lni topadi
        navbat = [(0, boshi, [boshi])]
        korilgan = set()
        while navbat:
            masofa, shahar, yol = heapq.heappop(navbat)
            if shahar == oxiri:
                return masofa, yol
            if shahar in korilgan:
                continue
            korilgan.add(shahar)
            for qoshni, km in self.yollar[shahar].items():
                if qoshni not in korilgan:
                    heapq.heappush(navbat, (masofa + km, qoshni, yol + [qoshni]))
        return None


def shahar_kiritish(matn):
    return input(matn).strip().title()


def main():
    xarita = Xarita()

    while True:
        print("\n===== MARSHRUT TOPUVCHI =====")
        print("1. Yo'l qo'shish")
        print("2. Yo'llar ro'yxati")
        print("3. Marshrut topish")
        print("4. Yo'lni o'chirish")
        print("0. Chiqish")
        tanlov = input("Tanlang: ").strip()

        if tanlov == "1":
            a = shahar_kiritish("Birinchi shahar: ")
            b = shahar_kiritish("Ikkinchi shahar: ")
            try:
                km = float(input("Masofa (km): "))
            except ValueError:
                print("Masofa son bo'lishi kerak!")
                continue
            if not a or not b or a == b or not 0 < km < float("inf"):
                print("Ma'lumot noto'g'ri!")
                continue
            xarita.yol_qoshish(a, b, km)
            print("Yo'l saqlandi.")

        elif tanlov == "2":
            chiqarilgan = set()
            for a, qoshnilar in xarita.yollar.items():
                for b, km in qoshnilar.items():
                    if b not in chiqarilgan:
                        print(f"{a} <-> {b}: {km:g} km")
                chiqarilgan.add(a)

        elif tanlov == "3":
            boshi = shahar_kiritish("Qayerdan: ")
            oxiri = shahar_kiritish("Qayerga: ")
            if boshi not in xarita.yollar or oxiri not in xarita.yollar:
                print("Bunday shahar xaritada yo'q!")
                continue
            natija = xarita.marshrut_topish(boshi, oxiri)
            if natija:
                masofa, yol = natija
                print("Marshrut:", " -> ".join(yol))
                print(f"Umumiy masofa: {masofa:g} km")
            else:
                print("Bu shaharlar orasida yo'l yo'q.")

        elif tanlov == "4":
            a = shahar_kiritish("Birinchi shahar: ")
            b = shahar_kiritish("Ikkinchi shahar: ")
            print("O'chirildi." if xarita.yol_ochirish(a, b) else "Bunday yo'l yo'q.")

        elif tanlov == "0":
            break
        else:
            print("Noto'g'ri tanlov!")


if __name__ == "__main__":
    main()
