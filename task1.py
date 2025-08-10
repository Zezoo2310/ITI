def is_prime(num):
    if num==1:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True

def generate_primes_dict(limit):
    primes_dict = {}
    counter=1
    for i in range(2, limit + 1):
        if is_prime(i):
            primes_dict[counter] = i
            counter += 1
    return primes_dict

def show_all(primes_dict):
    for key, v in primes_dict.items():
        print(f"Prime number #{key} = {v}")

def get_prime_by_position(primes_dict, pos):
    if pos in primes_dict:
        return primes_dict[pos]
    return "Not found"

limit = int(input("Enter the upper limit: "))
primes_dict = generate_primes_dict(limit)
print("completed\n\n")
print("menu:")
print("press 1 Show all prime numbers")
print("press 2 Get prime number by position")
print("press 3 Exit")
app_loop = True
while app_loop:
    choice = input("Enter your choice: ")
    if choice == "1":
        show_all(primes_dict)
    elif choice == "2":
        pos = int(input("Enter the position of the prime number you want to retrieve: "))
        prime_number = get_prime_by_position(primes_dict, pos)
        
        if prime_number:
            print(f"Prime number at position {pos} is: {prime_number}")
        else:
            print("Prime number is beyond the limit.")
    elif choice == "3":
        app_loop = False
    else:
        print("Invalid choice. Please try again.")