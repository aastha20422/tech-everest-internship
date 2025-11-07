#1. Use map() to sqaure numners
numbers = [1, 3, 5, 9]
square = list(map(lambda x:x*x, numbers))
print(square)

#2. Filter odd numnbers 
number = [ 1, 2, 3, 4, 5, 6, 7, 8, 9]
odd = list(filter(lambda x:x % 2 != 0, number))
print(odd)