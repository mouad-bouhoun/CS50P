#i = 0
#while i < 3:
#    print("meow")
#    i += 1

#for i in range(3):
#    print("meow")

#print("meow\n" * 3, end="")
x = input("what is your name? ")
while True:
    n = int(input("What's n? "))
    if n < 0:
        print("n must be a positive integer")
    if n > 0:
        break

for _ in range(n):
    print(x)