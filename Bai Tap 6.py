#bài 1
numbers = [1,2,3,4,5,6,7,8,9]
total = 0
for num in numbers:
    total += num
print(f'List:{numbers}\nTotal:{total}')
#bài 2
numbers = [1,2,3,4,5,6,7,8,9]
product = 1
for num in numbers:
    product *= num
print(f'Product:{product}')
#bài 3
numbers = [1,5,9,12,14,25]
if len(numbers) == 0:
    largest = None
    print('This list is empty')
else:
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
print(f'List:{numbers}\nLargest:{largest}')
#bài 4
numbers = [1,5,9,12,14,25]
if len(numbers) == 0:
    smallest = None
    print('This list is empty')
else:
    smallest = numbers[0]
    for num in numbers:
        if num < smallest:
            smallest = num
print(f'List:{numbers}\nSmallest:{smallest}')
#bài 5
sample_list = ['abc','xyz','aba','1221']
count = 0
for string in sample_list:
    if len(string) >= 2 and string[0] == string[-1]:
        count += 1
print(f'Count:{count}')
#bài 6
sample_list = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
n = len(sample_list)
for i in range(n):
    for j in range(0, n-i-1):
        if sample_list[j][-1] > sample_list[j+1][-1]:
            sample_list[j], sample_list[j+1] = sample_list[j+1], sample_list[j]
print(f'The list after sorting: {sample_list}')
#bài 7
og_list = [1,2,3,2,3,6,7,7,9,8]
unq_list = []
for item in og_list:
    found = False
    for unq_item in unq_list:
        if item == unq_item:
            found = True
            break
    if not found:
        unq_list.append(item)
print(f' List after removing duplicates: {unq_list}')
#bài 8
check_list = [[],[1,2,3],[],['a','b','c'],['Vamos','El Matador']]
for lst in check_list:
    print(f'List:{lst}')
    if len(lst) == 0:
        print('List is empty')
    else:
        print('List is not empty')
#bài 9
original_lst = [1,2,3]
copied_lst = []
print(f'Original list:{original_lst}')
for item in original_lst:
    copied_lst.append(item)
print(f'Copied list:{copied_lst}')
if original_lst is copied_lst:
    print('Original and copied list are the same')
else:
    print('Original and copied list are different')
#bài 10
words = ['Sainz','Leclerc','Max','George','Lewis','Senna','Kimi']
n = 5
long_words = []
print(f'Word list:{words}')
print(f'Minimum length:{n}')
for word in words:
    if len(word) > n:
        long_words.append(word)
print(f'Word longer than {n}: {long_words}')
#bài 11
def common_members(l1, l2):
    result = False
    for x in l1:
        for y in l2:
            if x == y:
                result = True
                return result
print(common_members([5,6,7],[1,2,3,4,5]))
print(common_members([5,6,7,8,9],[3,4]))
#bài 12
colors = ['Red','Green','White','Black','Pink','Yellow']
result_list = []
for i in range(len(colors)):
    if i not in [0,4,5]:
        result_list.append(colors[i])
print(result_list)
#bài 13
array_3d = [[['*' for _ in range(6)] for _ in range(4)] for _ in range(3)]
print(array_3d)
#bài 14
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
result = [n for n in numbers if n % 2 != 0]
print(result)  # [1, 3, 5, 7, 9]
#bài 15
import random
my_list = [1, 2, 3, 4, 5, 6]
random.shuffle(my_list)
print(my_list)
#bài 16
# Squares between 1 and 30
squares = [i*i for i in range(1, 31) if i*i <= 30]
result = squares[:5] + squares[-5:]
print(result)  # [1, 4, 9, 16, 25]
#bài 17
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
def all_primes(lst):
    return all(is_prime(x) for x in lst)
print(all_primes([0, 3, 4, 7, 9]))
print(all_primes([3, 5, 7, 13]))
print(all_primes([1, 5, 3]))
#bài 18
import itertools
data = [1, 2, 3]
permutations = list(itertools.permutations(data))
print(permutations)
#bài 19
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
diff1 = list(set(list1) - set(list2))
diff2 = list(set(list2) - set(list1))
print("Difference (list1 - list2):", diff1)
print("Difference (list2 - list1):", diff2)
#bài 20
my_list = ['a', 'b', 'c', 'd']
for index, value in enumerate(my_list):
    print(f"Index: {index}, Value: {value}")
#bài 21
chars = ['C', 'h', 'a', 'r', 'l','e','s']
result = ''.join(chars)
print(result)
#bài 22
lst = ['C', 'a', 'r', 'l','o','s']
print(lst.index('r'))
#bài 23
import itertools
nested = [[1, 2], [3, 4], [5]]
flat = list(itertools.chain.from_iterable(nested))
print(flat)
#bài 24
list1 = ['Scuderia', 'Ferrari']
list2 = ['HP']
list1.extend(list2)
print(list1)
#bài 25
import random
items = [10, 20, 30, 40]
print(random.choice(items))
#bài 26
def circularly_identical(list1, list2):
    return len(list1) == len(list2) and "".join(map(str, list2)) in "".join(map(str, list1*2))
print(circularly_identical([1,2,3], [2,3,1]))
#bài 27
nums = [5, 2, 8, 1, 9]
print(sorted(set(nums))[1])
#bài 28
nums = [5, 2, 8, 1, 9]
print(sorted(set(nums))[-2])
#bài 29
nums = [1, 2, 2, 3, 4, 4, 5]
print(list(set(nums)))
#bài 30
from collections import Counter
nums = [1, 2, 2, 3, 4, 4, 5]
print(Counter(nums))
#bài 31
nums = [10, 20, 30, 40, 50]
low, high = 15, 45
count = sum(low <= x <= high for x in nums)
print(count)
#bài 32
def is_sublist(lst, sub):
    for i in range(len(lst) - len(sub) + 1):
        if lst[i:i+len(sub)] == sub:
            return True
    return False
print(is_sublist([1,2,3,4], [2,3]))
#bài 33
def all_sublists(lst):
    return [lst[i:j] for i in range(len(lst)) for j in range(i+1, len(lst)+1)]
print(all_sublists([1,2,3]))
#bài 34
def sieve_of_eratosthenes(n):
    if n < 2:
        return []
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, n + 1, i):
                is_prime[j] = False
    primes = []
    for i in range(2, n + 1):
        if is_prime[i]:
            primes.append(i)
    return primes
n = 30
primes = sieve_of_eratosthenes(n)
print(f"Prime numbers up to {n}: {primes}")
#bài 35
lst, n = ['p', 'q'], 5
result = [x+str(i) for i in range(1, n+1) for x in lst]
print(result)
#bài 36
x = 100
print(id(x))
#bài 37
list1, list2 = [1,2,3,4], [3,4,5,6]
print(list(set(list1) & set(list2)))
#bài 38
lst = [0,1,2,3,4,5]
for i in range(0, len(lst)-1, 2):
    lst[i], lst[i+1] = lst[i+1], lst[i]
print(lst)
#bài 39
numbers = [11, 33, 50]
result_str = ''
for num in numbers:
    result_str += str(num)
result_int = int(result_str)
print(f"List: {numbers}")
print(f"Integer: {result_int}")
#bài 40
from collections import defaultdict
words = ["apple", "banana", "apricot", "cherry"]
d = defaultdict(list)
for w in words:
    d[w[0]].append(w)
print(dict(d))
#bài 41
lists = [[] for _ in range(3)]
print(lists)
#bài 42
list1, list2 = ['a','b','c','d','e','f'], ['d','e','f','g','h']
missing = list(set(list1) - set(list2))
additional = list(set(list2) - set(list1))
print("Missing:", missing)
print("Additional:", additional)
#bài 43
lst = [1, 2, 3]
a, b, c = lst
print(a, b, c)
#bài 44
print([list(range(i, i+5)) for i in range(1, 21, 5)])
#bài 45
pair = (5, 2)
print(sorted(set(pair)))
#bài 46
lst = [1,2,3,4,5,6]
print(lst[::2])
#bài 47
lst = [1, 2, 3]
element = 0
new_list = [y for x in lst for y in (element, x)]
print(new_list)
#bài 48
nested = [[1,2], [3,4], [5]]
for sub in nested:
    print(sub)
#bài 49
colors = ["Black", "Red", "Maroon", "Yellow"]
codes = ["#000000", "#FF0000", "#800000", "#FFFF00"]
result = [{"color_name": c, "color_code": code} for c, code in zip(colors, codes)]
print(result)
#bài 50
data = [{'name': 'Leclerc', 'age': 28}, {'name': 'Sainz', 'age': 31}, {'name': 'Verstappen', 'age': 28}]
print(sorted(data, key=lambda x: x['age']))
