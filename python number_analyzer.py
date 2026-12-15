
import tkinter as tk


# =====================================
# 1. NUMBER ANALYSIS FUNCTIONS
# =====================================

# Even / Odd
def check_even_odd(num):
    if num % 2 == 0:
        return "Even Number"
    else:
        return "Odd Number"


# Prime Number
def check_prime(num):
    if num < 2:
        return "Not a Prime Number"

    is_prime = True

    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        return "Prime Number"
    else:
        return "Not a Prime Number"


# Palindrome Number
def check_palindrome(num):
    if num < 0:
        return "Not a Palindrome"

    original = num
    temp = num
    reverse = 0

    while temp > 0:
        digit = temp % 10
        reverse = reverse * 10 + digit
        temp = temp // 10

    if original == reverse:
        return "Palindrome Number"
    else:
        return "Not a Palindrome"


# Armstrong Number
def check_armstrong(num):
    if num < 0:
        return "Not an Armstrong Number"

    original = num
    temp = num
    digits = 0

    while temp > 0:
        temp = temp // 10
        digits += 1

    if num == 0:
        digits = 1

    total = 0
    temp = num

    while temp > 0:
        digit = temp % 10
        total = total + digit ** digits
        temp = temp // 10

    if total == original:
        return "Armstrong Number"
    else:
        return "Not an Armstrong Number"


# Strong Number
def check_strong(num):
    if num < 0:
        return "Not a Strong Number"

    original = num
    temp = num
    total = 0

    if num == 0:
        total = 1

    while temp > 0:
        digit = temp % 10

        fact = 1

        for i in range(1, digit + 1):
            fact = fact * i

        total = total + fact
        temp = temp // 10

    if original == total:
        return "Strong Number"
    else:
        return "Not a Strong Number"


# =====================================
# 2. MAIN ANALYZE FUNCTION
# =====================================

def analyze_number():

    user_input = entry.get()

    if user_input.strip() == "":
        result_label.config(text="Please enter a number!")
        return

    try:
        number = int(user_input)

        even_odd = check_even_odd(number)
        prime = check_prime(number)
        palindrome = check_palindrome(number)
        armstrong = check_armstrong(number)
        strong = check_strong(number)

        results = (
            f"Number: {number}\n\n"
            f"Even / Odd: {even_odd}\n"
            f"Prime: {prime}\n"
            f"Palindrome: {palindrome}\n"
            f"Armstrong: {armstrong}\n"
            f"Strong: {strong}"
        )

        result_label.config(text=results)

    except ValueError:
        result_label.config(text="Please enter a valid integer!")


# =====================================
# 3. GUI DESIGN
# =====================================

root = tk.Tk()

root.title("Number Analyzer")
root.geometry("720x550")
root.configure(bg="#f0f2f5")

# Heading
heading = tk.Label(
    root,
    text="NUMBER ANALYZER",
    font=("Arial", 25, "bold"),
    fg="#1e293b",
    bg="#f0f2f5"
)
heading.pack(pady=20)

# Instruction
instruction = tk.Label(
    root,
    text="Enter a number to analyze",
    font=("Arial", 13),
    bg="#f0f2f5"
)
instruction.pack(pady=5)

# Input field
entry = tk.Entry(
    root,
    font=("Arial", 17),
    justify="center",
    width=20
)
entry.pack(pady=12)

# Analyze button
button = tk.Button(
    root,
    text="ANALYZE",
    font=("Arial", 13, "bold"),
    bg="#2563eb",
    fg="white",
    padx=25,
    pady=8,
    command=analyze_number
)
button.pack(pady=10)

# Results
result_label = tk.Label(
    root,
    text="Your results will appear here",
    font=("Arial", 13),
    fg="#1e293b",
    bg="#f0f2f5",
    justify="left",
    anchor="w"
)
result_label.pack(pady=20)


# Start application
root.mainloop()
