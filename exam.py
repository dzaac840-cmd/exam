import urllib.request
import re
FILE_NAME = "sites.txt"
def load_sites():
    try:
        with open(FILE_NAME, "r") as f:
            return [line.strip() for line in f.readlines()]
    except:
        return []
def save_site(url):
    with open(FILE_NAME, "a") as f:
        f.write(url + "\n")
def clear_sites():
    open(FILE_NAME, "w").close()
def count_word(url, word):
    try:
        req = urllib.request.urlopen(url, timeout=5)
        html = req.read().decode("utf-8", errors="ignore")
        text = re.sub(r"<[^>]+>", " ", html)
        return text.lower().count(word.lower())
    except:
        return -1
while True:
    print("\n=== SEARCH SYSTEM ===")
    print("1. Додати сайт")
    print("2. Пошук")
    print("3. Очистити")
    print("4. Вийти")
    choice = input("Вибір: ")
    if choice == "1":

        url = input("URL: ")
        if url.startswith("http"):
            save_site(url)
            print("Збережено")
        else:
            print("Неправильний URL")

    elif choice == "2":
        word = input("Слово: ")
        sites = load_sites()
        if not sites:
            print("Нема сайтів")
            continue
        results = []
        for url in sites:
            count = count_word(url, word)
            if count > 0:
                results.append((url, count))
        results.sort(key=lambda x: x[1], reverse=True)
        if results:
            print("\nРезультати:")
            for url, count in results:
                print(f"{url} -> {count}")
        else:
            print("Нічого не знайдено")

    elif choice == "3":
        clear_sites()
        print("Очищено")

    elif choice == "4":
        print("Вихід...")
        break