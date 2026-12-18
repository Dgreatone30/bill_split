# Making a simple Python project suing learnings from Lecture 0,1,2 & 3 from Harvard's CS50:

# a cLEAN cli TOOL THAT AVOIDS valueError crashes on bad numbers and rejects negative/zero edge cases.

# Defining main first so we can callit out later to run the program.
def main():
    subtotal = get_positive_float("Subtotal (₹): ")
    tip_pct = get_tip_percent("Tip % (eg. 10, 15, 20%): ")
    people = get_positive_int("Number of people to split the bill with: ")

    tip_amount = subtotal * (tip_pct/100)
    total = subtotal + tip_amount
    per_person = total/people

    print(f"Tip: ₹{tip_amount:.2f}")
    print(f"Total: ₹{total:.2f}")
    print(f"Per Person: ₹{per_person:.2f}")

# Now defining each function which we created for the program. 

def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            pass
        else:
            if value > 0:
                return value

def get_tip_percent(prompt):
    while True:
        try:
            pct = float(input(prompt))
        except ValueError:
            pass
        else:
            if pct >= 0:
                return pct

def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            pass
        else:
            if value >= 1:
                return value

if __name__ == "__main__":
    main()