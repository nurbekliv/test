# 1. upper() → hamma harflarni katta qiladi
s1 = "python"
s1.upper()  # "PYTHON"

# 2. lower() → hamma harflarni kichik qiladi
s2 = "PYTHON"
s2.lower()  # "python"

# 3. capitalize() → birinchi harfni katta qiladi
s3 = "hello world"
s3.capitalize()  # "Hello world"

# 4. title() → har bir so‘zning bosh harfini katta qiladi
s4 = "python string functions"
s4.title()  # "Python String Functions"

# 5. strip() → bo‘sh joylarni (space) olib tashlaydi
s5 = "   hello   "
s5.strip()  # "hello"

# 6. lstrip() → chap tarafdagi bo‘sh joylarni olib tashlaydi
s6 = "   hello"
s6.lstrip()  # "hello"

# 7. rstrip() → o‘ng tarafdagi bo‘sh joylarni olib tashlaydi
s7 = "hello   "
s7.rstrip()  # "hello"

# 8. replace() → belgini yoki so‘zni almashtiradi
s8 = "I like Java"
s8.replace("Java", "Python")  # "I like Python"

# 9. split() → stringni list qilib bo‘ladi
s9 = "a,b,c"
s9.split(",")  # ["a", "b", "c"]

# 10. join() → listni string qilib qo‘shadi
s10 = ["a", "b", "c"]
",".join(s10)  # "a,b,c"

# 11. find() → belgining indeksini qaytaradi (topilmasa -1)
s11 = "hello"
s11.find("e")  # 1

# 12. index() → find() ga o‘xshaydi, lekin topilmasa xato beradi
s12 = "hello"
s12.index("o")  # 4

# 13. count() → belgilar sonini sanaydi
s13 = "banana"
s13.count("a")  # 3

# 14. startswith() → string shu bilan boshlanadimi?
s14 = "python"
s14.startswith("py")  # True

# 15. endswith() → string shu bilan tugaydimi?
s15 = "python"
s15.endswith("on")  # True

# 16. isalpha() → faqat harfmi?
s16 = "abc"
s16.isalpha()  # True

# 17. isdigit() → faqat raqamlardan iboratmi?
s17 = "12345"
s17.isdigit()  # True

# 18. isalnum() → faqat harf va raqamdan iboratmi?
s18 = "abc123"
s18.isalnum()  # True

# 19. isspace() → faqat bo‘sh joylarmi?
s19 = "   "
s19.isspace()  # True

# 20. swapcase() → katta ↔ kichik harflarni almashtiradi
s20 = "PyThOn"
s20.swapcase()  # "pYtHoN"

# 21. zfill() → sonlarni 0 bilan to‘ldiradi
s21 = "42"
s21.zfill(5)  # "00042"

# 22. rjust() → chapdan bo‘sh joy qo‘shib to‘ldiradi
s22 = "42"
s22.rjust(5, "_")  # "___42"

# 23. ljust() → o‘ngdan bo‘sh joy qo‘shib to‘ldiradi
s23 = "42"
s23.ljust(5, "_")  # "42___"

# 24. center() → o‘rtaga joylashtiradi
s24 = "42"
s24.center(6, "-")  # "--42--"

# 25. casefold() → lower() ga o‘xshaydi, lekin kuchliroq (har xil alifbo uchun)
s25 = "PYTHON ß"
s25.casefold()  # "python ss"
