import json

try:
    with open(r"D:\PR\P\prrr2\notice.json", "r", encoding="utf-8") as f:
        dictionary_table = json.load(f)
except:
    dictionary_table = []

def add_notices():
    ad_n = {
        "data" : input("Podaj date do wykonania zadania: "),
        "zadanie" : input("Podaj tresc zadania do wykonania: ")
    }
    dictionary_table.append(ad_n)
    with open(r"D:\PR\P\prrr2\notice.json", "w", encoding="utf-8") as plik_json:
        json.dump(dictionary_table, plik_json, ensure_ascii=False, indent=4)


def show_notices():
    if not dictionary_table:
        print("Brak zadan.")
        return

    for i, zad in enumerate(dictionary_table, start=1):
        print(f"{i}. [{zad['data']}] {zad['zadanie']}")


def delete_notices():
    show_notices()
    printed_index = input("Zadanie pod ktorym indeksem chcesz usunac?: ")
    dictionary_table.pop(int(printed_index) - 1)

    with open(r"D:\PR\P\prrr2\notice.json", "w", encoding="utf-8") as f:
        json.dump(dictionary_table, f, ensure_ascii=False, indent=4)


if __name__ == '__main__':
    while True:
        try:
            wybor = input(
                "1 - dodaj zadanie\n"
                "2 - usun zadanie\n"
                "3 - wyswietl liste zadan\n"
                "4 - wylacz program\n"
                "----------> "
            )

            match wybor:
                case "1":
                    add_notices()
                case "2":
                    delete_notices()
                case "3":
                    show_notices()
                case "4":
                    break
        except KeyboardInterrupt:
            break
