# n1
# file=open("1e.txt")
# sonlar=file.read()
# sonlar=list(map(int, sonlar.split()))
# for i in sonlar:
#     print(chr(i), end="")
# file.close()

# n2
# try:
#     file=open("2e.txt", 'r', encoding="utf-8")
#     soz=input("So'z kiriting: ").lower()
#     matn=file.read().lower()
#     if soz in matn:
#         print("Siz kiritgan so'z faylda bor")
#     else:
#         print("Bu so'z matnda yo'q")
#     file.close()
# except FileNotFoundError:
#     print("Fayl topilmadi")

# n3
# try:
#     file=open("3e.txt")
#     matn=file.read()
#     matn=list(map(str, matn.split()))
#     for i in matn:
#         print(i.capitalize(), end=' ')
#     file.close()
# except FileNotFoundError:
#     print("Fayl topilmadi")

# n4
# try:
#     file = open("4e.txt")
#     sonlar=file.read()
#     sonlar=list(map(int, sonlar.split()))
#     print(round(sum(sonlar)/len(sonlar)))
#     file.close()
# except FileNotFoundError:
#     print("Fayl topilmadi")