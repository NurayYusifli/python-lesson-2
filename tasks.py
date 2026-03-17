# 1	🇦🇿  Üç fərqli data tipindən (string, int, bool) ibarət list yarat və çap et.
# 🇬🇧  Create a list with three different data types (string, int, bool) and print it.

list = ["Nuray", 2006, True]
print(list)

# 2	🇦🇿  Bir listin type()-ini yoxla — nəticəsi nə olur?
# 🇬🇧  Check the type() of a list — what is the result?

list = ["Nuray", 2006, True]
print(type(list))


# 3	🇦🇿  len() funksiyası ilə listin uzunluğunu tap.
# 🇬🇧  Use the len() function to find the length of a list.

list = ["Nuray", 2006, True]
print(len(list))


# 4	🇦🇿  List dəyişməzdir (immutable) yoxsa dəyişkən (mutable)? Bunu kodla sübut et.
# 🇬🇧  Is a list immutable or mutable? Prove it with code.

list = ["Nuray", 2006, True]
print(list)
print(id(list))
list[1] = 'Sevgi'
print(list)
print(id(list))
# dəyişkən (mutable) dir.


# 5	🇦🇿  İçindəki elementlər eyni olan iki list yarat, == ilə müqayisə et.
# 🇬🇧  Create two lists with the same elements and compare them with ==.

list_1 = ["Nuray", 2006, True]
list_2 = ["Nuray", 2006, True]
equality = list_1 == list_2
print(equality)


# 6	🇦🇿  Listdəki ikinci elementə indeks ilə müraciət et.
# 🇬🇧  Access the second item of a list using its index.

list = ["Nuray", 2006, True]
print(list[2])


# 7	🇦🇿  Mənfi indeks istifadə edərək sondan ikinci elementi götür.
# 🇬🇧  Use a negative index to get the second-to-last element.

list = ["Nuray", 2006, True]
print(list[-2])


# 8	🇦🇿  Slice ilə listdəki 2-ci-dən 4-cü elementə qədər olan hissəni götür.
# 🇬🇧  Use a slice to get items from index 2 to 4 (inclusive).

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
print(list[2:5])


# 9	🇦🇿  Slice-da başlanğıc və son indeksi boş buraxaraq listin əvvəlindən/sonundan götür.
# 🇬🇧  Omit the start or end index in a slice to get from beginning or to end.

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
print(list[:])
print(list[2:])
print(list[:5])


# 10	🇦🇿  in operatoru ilə bir elementin listdə olub-olmadığını yoxla.
# 🇬🇧  Use the in operator to check if an element exists in a list.

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
print("Nuray" in list)


# 11	🇦🇿  Listin birinci elementini başqa bir dəyərlə əvəz et.
# 🇬🇧  Replace the first item of a list with a different value.

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
list[0] = "Xelil"
print(list)


# 12	🇦🇿  Slice assignment ilə listin 2-5-ci elementlərini eyni anda dəyiş.
# 🇬🇧  Use slice assignment to change items 2 through 4 at once.

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
list[2:5] = [21, "Xelil", "Murad"]
print(list)


# 13	🇦🇿  Slice assignment ilə 2 elementi 3 yeni dəyərlə əvəz et (uzunluq dəyişsin).
# 🇬🇧  Replace 2 items with 3 new values using slice assignment (list grows).

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
list[2:4] = [21, "Xelil", "Murad"]
print(list)


# 14	🇦🇿  Slice assignment ilə listin əvvəlinə yeni elementlər əlavə et (heç nə silmə).
# 🇬🇧  Insert new items at the beginning of a list using slice assignment without removing anything.

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
list[:0] = [21, "Xelil", "Murad"]
print(list)


# 15	🇦🇿  Listin son iki elementini slice assignment ilə sil.
# 🇬🇧  Delete the last two elements of a list using slice assignment (assign empty list).

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
list[4:] = []
print(list)


# 16	🇦🇿  append() ilə listə yeni bir element əlavə et.
# 🇬🇧  Add a new item to the end of a list using append().

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
list.append("Xelil")
print(list)


# 17	🇦🇿  insert() ilə listin ortasına (indeks 2-yə) bir element daxil et.
# 🇬🇧  Insert a new element at index 2 using insert().

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
list.insert(2, "Xelil")
print(list)


# 18	🇦🇿  extend() ilə bir listi digər listin sonuna birləşdir.
# 🇬🇧  Use extend() to append another list to an existing list.

list_1 = ["Nuray", 2006, True]
list_2 = ["Sevgi", 2005, False]
list_1.extend(list_2)
print(list_1)

# 19	🇦🇿  extend() ilə bir tuple-ın elementlərini listə əlavə et.
# 🇬🇧  Use extend() to add elements from a tuple into a list.

list_1 = ["Nuray", 2006, True]
list_2 = ("Sevgi", 2005, False)
list_1.extend(list_2)
print(list_1)


# 20	🇦🇿  + operatoru ilə iki listi birləşdir (yeni list yarat).
# 🇬🇧  Concatenate two lists with the + operator to create a new list.

list_1 = ["Nuray", 2006, True]
list_2 = ["Sevgi", 2005, False]
list = list_1 + list_2
print(list)


# 21	🇦🇿  remove() ilə listdən müəyyən bir dəyəri sil.
# 🇬🇧  Use remove() to delete a specific value from a list.

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
list.remove(2006)
print(list)


# 22	🇦🇿  pop() ilə sonuncu elementi listdən çıxar.
# 🇬🇧  Use pop() to remove the last item from a list.

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
print(list.pop())


# 23	🇦🇿  pop(1) ilə ikinci elementi listdən çıxar.
# 🇬🇧  Use pop(1) to remove the item at index 1 from a list.

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
print(list.pop(1))


# 24	🇦🇿  del açar sözü ilə listin ilk elementini sil.
# 🇬🇧  Use the del keyword to delete the first item of a list.

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
del list[0]
print(list)

# 25	🇦🇿  clear() ilə listin bütün elementlərini sil (list özü qalsın).
# 🇬🇧  Use clear() to remove all items from a list (keep the list itself).

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
print(list.clear())


# 26	🇦🇿  for dövrüsü ilə listin hər elementini çap et.
# 🇬🇧  Use a for loop to print each item in a list.

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
for i in list:
    print(i)


# 27	🇦🇿  range(len()) istifadə edərək indeks nömrəsi ilə listə daxil ol.
# 🇬🇧  Use range(len()) to loop through a list using index numbers.

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
for i in range(len(list)):
    print(list[i])


# 28	🇦🇿  while dövrüsü ilə listin elementlərini gəz.
# 🇬🇧  Loop through a list using a while loop.

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
i = 0
while i < len(list):
    print(list[i])
    i += 1


# 29	🇦🇿  enumerate() ilə hər elementin indeksini və dəyərini birlikdə çap et.
# 🇬🇧  Use enumerate() to print both index and value of each element.

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
for index, deyer in enumerate(list):
    print(f"{index}: {deyer}")


# 30	🇦🇿  Listdəki yalnız cüt indeksdəki elementləri çap et (loop + şərt ilə).
# 🇬🇧  Print only elements at even indexes using a loop and condition.

list = ["Nuray", 2006, True,"Sevgi", 2005, False]
for i in range(len(list)):
    if i % 2 == 0:
        print(f"{i}: {list[i]}")


# 31	🇦🇿  List comprehension ilə 1-dən 20-yə kimi olan bütün ədədlər listini yarat.
# 🇬🇧  Use list comprehension to create a list of all numbers from 1 to 20.

num = []
for i in range(1, 21):
    num.append(i)
print(num)



# 32	🇦🇿  Comprehension ilə listdən yalnız 'a' hərfini ehtiva edən sözləri fil­tr et.
# 🇬🇧  Use comprehension to filter words containing the letter 'a' from a list.

list = ["Nuray", "2006", "True","Sevgi", "2005", "False"]
filtered = []
for listed in list:
    if 'a' in listed:
        filtered.append(listed)
print(filtered)


# 33	🇦🇿  Comprehension ilə hər ədədin kubunu hesabla.
# 🇬🇧  Calculate the cube of each number using list comprehension.

num = [1, 2, 3, 4, 5]
cub = []
for i in num:
    cub.append(i**3)
print(cub)


# 34	🇦🇿  Şərtli (if-else) ifadəni comprehension içinə daxil edərək mənfini 0-a çevir.
# 🇬🇧  Include an if-else expression inside comprehension to convert negatives to 0.

num = [-3, -1, 0, 2, 5]

result = []
for i in num:
    if i < 0:
        result.append(0)
    else:
        result.append(i)
print(result)


# 35	🇦🇿  Nested list comprehension ilə çarpma cədvəli (5x5) yarat.
# 🇬🇧  Create a 5x5 multiplication table using nested list comprehension.

table = []
for i in range(1, 6):
    row = []
    for j in range(1, 6):
        row.append(i * j)
    table.append(row)
for row in table:
    print(row)


# 36	🇦🇿  sort() ilə rəqəmlər listini artan sırada sırala.
# 🇬🇧  Sort a list of numbers in ascending order using sort().

num = [5, 2, 9, 1, 7]
num.sort()
print(num)


# 37	🇦🇿  sort(reverse=True) ilə sözlər listini azalan əlifba sırasında sırala.
# 🇬🇧  Sort a list of words in descending alphabetical order using sort(reverse=True).

list = ["Nuray", "2006", "True","Sevgi", "2005", "False"]
list.sort(reverse=True)
print(list)


# 38	🇦🇿  sort(key=len) ilə sözlər listini uzunluğuna görə sırala.
# 🇬🇧  Sort a list of words by length using sort(key=len).

list = ["Nuray", "2006", "True","Sevgi", "2005", "False"]
list.sort(key=len)
print(list)


# 39	🇦🇿  sorted() ilə orijinal listi dəyişmədən sıralanmış yeni list qaytar.
# 🇬🇧  Use sorted() to return a sorted copy without modifying the original list.

num = [5, 2, 9, 1, 7]
list = sorted(num)
print(list)
print(num)


# 40	🇦🇿  reverse() ilə listin elementlərinin sırasını tərsinə çevir.
# 🇬🇧  Reverse the order of a list using reverse().

num = [1, 2, 3, 4, 5]
num.reverse()
print(num)


# 41	🇦🇿  copy() metodu ilə listin surətini çıxar, orijinalı dəyiş, surətin dəyişmədiyini gör.
# 🇬🇧  Copy a list with copy(), modify the original, and verify the copy is unchanged.

a = [1, 2, 3]
b = a.copy()
a.append(4)
print(a)
print(b) 


# 42	🇦🇿  list() konstruktoru ilə listin kopyasını yarat.
# 🇬🇧  Create a copy of a list using the list() constructor.

a = [1, 2, 3]
b = list(a)
a.append(4)
print(a)
print(b)


# 43	🇦🇿  Slice [:] ilə tam listin kopyasını çıxar.
# 🇬🇧  Copy an entire list using the full slice [:].

a = [1, 2, 3]
b = a[:]
a.append(4)
print(a)
print(b)


# 44	🇦🇿  Sadə mənimsətmə (=) ilə surət çıxarmağı sına — fərqi sübut et.
# 🇬🇧  Try copying a list with simple assignment (=) and prove the difference.

a = [1, 2, 3]
b = a  
a.append(4)
print(a)
print(b)


# 45	🇦🇿  import copy; deepcopy() ilə nested listin tam müstəqil kopyasını yarat.
# 🇬🇧  Use deepcopy() from the copy module to create a fully independent copy of a nested list.

import copy
a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)
a[0].append(99)
print(a)
print(b)  


# 46	🇦🇿  + operatoru ilə iki listi birləşdir.
# 🇬🇧  Join two lists using the + operator.

a = [1, 2]
b = [3, 4]
c = a + b
print(c)


# 47	🇦🇿  extend() metodu ilə birinci listə ikinci listin elementlərini əlavə et.
# 🇬🇧  Use extend() to add all elements of one list to another.

a = [1, 2]
b = [3, 4]
a.extend(b)
print(a)


# 48	🇦🇿  for loop ilə ikinci listin elementlərini birinciyə append et.
# 🇬🇧  Manually join two lists by appending each item of the second to the first using a for loop.

a = [1, 2]
b = [3, 4]
for i in b:
    a.append(i)
print(a)


# 49	🇦🇿  * operatoru ilə listi üç dəfə təkrar et.
# 🇬🇧  Repeat a list three times using the * operator.

a = [1, 2, 3]
b = a * 3
print(b)


# 50	🇦🇿  + ilə birləşdirmə və extend() arasındakı fərqi göstər (in-place vs yeni list).
# 🇬🇧  Show the difference between + concatenation and extend() — in-place vs new list.

a = [1, 2]
b = [3, 4]
c = a + b 
print(c)
print(a)
a.extend(b)
print(a)