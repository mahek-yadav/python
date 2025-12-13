square = lambda x: x * x # nameless function to square a number, to reduce code size
print(square(5))

nums = [1, 2, 3, 4, 5]
result = list(map(lambda x: x * 2, nums)) # doubles each number in the list using map and lambda
print(result)

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_nums = list(filter(lambda x: x % 2 == 0, nums)) #
print(even_nums)

students = [('Alice', 85), ('bob', 92)]
students.sort(key=lambda x: x[1], reverse=True) # sorts students by score in descending order
print(students)
# sort gives ascending order by default; reverse=True for descending and reverse = False for ascending

username = "Hazel"
password = "1234"
logged_in = False

def login_required(func):
    """Decorator that requires a user to be logged in before calling the function.

    - Prompts for username/password the first time.
    - Reuses the module-level `username` and `password` defined above.
    - If already logged in, the wrapped function runs immediately.
    """
    from functools import wraps

    @wraps(func)
    def wrapper(*args, **kwargs):
        global logged_in
        # If not logged in, prompt for credentials
        if not logged_in:
            u = input("Enter username: ")
            p = input("Enter password: ")
            if u == username and p == password:
                logged_in = True
                print("Login successful!")
            else:
                print("Invalid credentials. Access denied.")
                return
        # If logged in (either already or just now), call the function
        return func(*args, **kwargs)

    return wrapper


@login_required
def greet():
    print('hello welcome to your profile!')

greet()