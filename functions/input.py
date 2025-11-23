# name, age, city = input("ism, yosh, shahar: ").split()
# print(name, age, city)

# a, b, c = map(int, input("3ta son: ").split())
# print(a, b, c)

# rows = 2
# matrix = [list(map(int, input().split())) for _ in range(rows)]
# print(matrix)

# rows = 2
# cols = 3
# matrix = []

# for i in range(rows):
#     while True:
#         row = list(map(int, input(f"{i+1}-qator uchun {cols} ta son kiriting: ").split()))
#         if len(row) == cols:
#             break  # to‘g‘ri son kiritsa chiqadi
#         print(f"Xato! Siz {cols} ta son kiritishingiz kerak.")
#     matrix.append(row)

# print("Natija:")
# for r in matrix:
#     print(r)







rows = 2
cols = 3
matrix = []
for i in range(rows):
    while True:
        row = list(map(int, input(f"{i+1} qatorga {cols}ta raqam kiriting: ").split()))
        if len(row) == cols:
            break
        print('xato bo\'ldi ')
    matrix.append(row)

print("natija: \n")
for i in matrix:
    print(i)
        
