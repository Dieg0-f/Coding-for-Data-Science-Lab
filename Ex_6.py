# =====================================================================
# CODING FOR DATA SCIENCE AND ANALYTICS
# Exercise Session 6: Lists, Tuples, and Dictionaries - Solutions
# =====================================================================

# ---------------------------------------------------------------------
# EXERCISE 1: Finding All Indices in a List (.index() vs enumerate())
# ---------------------------------------------------------------------
print("--- EXERCISE 1: FINDING ALL INDICES IN A LIST ---\n")

numbers = [4, 3, 5, 6, 4, 1, 4, 9]
target_val = 4

# VERSION 1: Using .index() inside a for loop
def find_all_v1(lst, target):
    """Finds all indices of 'target' using lst.index(target, start)."""
    indices = []
    start_pos = 0
    
    # Count how many times the target appears so we know how many times to loop
    occurrences = lst.count(target)
    
    for _ in range(occurrences):
        # Search for 'target' starting from 'start_pos'
        found_idx = lst.index(target, start_pos)
        indices.append(found_idx)
        # Update start_pos to look after the current match in the next iteration
        start_pos = found_idx + 1
        
    return indices

# Alternative Version 1:
def find_all_v1_slides(lst, target):
    """Calls lst.index(target, i) whenever the element at index i matches."""
    indices = []
    for i in range(len(lst)):
        if lst[i] == target:
            indices.append(lst.index(target, i))
    return indices

# VERSION 2: Using enumerate() without calling .index()
def find_all_v2(lst, target):
    """Finds all indices of 'target' in a single pass using enumerate()."""
    indices = []
    # enumerate() gives both the index (i) and the value (val) at each step
    for i, val in enumerate(lst):
        if val == target:
            indices.append(i)
    return indices

print(f"Numbers list: {numbers}")
print(f"Target value: {target_val}")
print(f"Version 1 (.index()):    {find_all_v1(numbers, target_val)}")
print(f"Version 2 (enumerate()): {find_all_v2(numbers, target_val)}")
print("\n" + "="*55 + "\n")


# ---------------------------------------------------------------------
# EXERCISE 2: Simulating a Stack - Text Editor "Undo"
# ---------------------------------------------------------------------
print("--- EXERCISE 2: SIMULATING A STACK (TEXT EDITOR UNDO) ---\n")

# A list can act as a Stack (LIFO: Last-In, First-Out) using .append() and .pop()
document = []
is_editing = True  # Sentinel variable

print("Commands: type a word to add it, 'undo' to remove last, 'print' to view, 'exit' to quit.")

while is_editing:
    user_input = input("\nEnter a word or command: ")
    command = user_input.lower()
    
    # 1. Exit condition (Sentinel)
    if command == "exit":
        is_editing = False
        
    # 2. Undo condition: remove the last inserted word
    elif command == "undo":
        # Check that the list is not empty before calling .pop() to avoid IndexError
        if len(document) > 0:
            removed = document.pop()
            print(f"-> Undo successful! Removed: '{removed}'")
        else:
            print("-> Nothing to undo! The document is empty.")
            
    # 3. Print condition: display current words
    elif command == "print":
        print(f"-> Current words in document: {document}")
        
    # 4. Normal word: add it to the end of the document
    else:
        document.append(user_input)
        print(f"-> Added '{user_input}' to document.")

print("\nFinal document list:", document)
print("Final text:", " ".join(document))
print("\n" + "="*55 + "\n")


# ---------------------------------------------------------------------
# EXERCISE 3: Dictionaries - Corporate Acronym Expander
# ---------------------------------------------------------------------
print("--- EXERCISE 3: CORPORATE ACRONYM EXPANDER ---\n")

acronyms = {
    "asap": "as soon as possible",
    "roi": "return on investment",
    "kpi": "key performance indicator",
    "b2b": "business to business",
    "ceo": "chief executive officer"
}

# 1. Add "ai" and remove "b2b"
acronyms["ai"] = "artificial intelligence"
acronyms.pop("b2b")  # Alternatively: del acronyms["b2b"]

print("Updated acronyms dictionary:")
print(acronyms, "\n")

# 2. Rebuild the sentence by replacing known acronyms with their full text
sentence = "The ceo wants the kpi and roi asap"
words = sentence.split()  # Splits the sentence into a list of words

expanded_words = []
for word in words:
    # .get(key, default) checks if 'word.lower()' is a key in 'acronyms'.
    # If found, it returns the full meaning; otherwise, it returns the original 'word'.
    replacement = acronyms.get(word.lower(), word)
    expanded_words.append(replacement)

# Join the words back into a single string separated by spaces
rebuilt_sentence = " ".join(expanded_words)

print(f"Original sentence: {sentence}")
print(f"Expanded sentence: {rebuilt_sentence}")
print("\n" + "="*55 + "\n")


# ---------------------------------------------------------------------
# EXERCISE 4: Credit Card Statement (Mixed Data Structures)
# ---------------------------------------------------------------------
print("--- EXERCISE 4: CREDIT CARD STATEMENT ---\n")

transactions = [
    ("Food", 45), ("Transport", 20), ("Food", 30),
    ("Entertainment", 60), ("Transport", 15),
    ("Food", 25), ("Entertainment", 40), ("Shopping", 80)
]

# Dictionary to accumulate total expenses per category
expenses_by_category = {}

# 1 & 2. Loop through the list of tuples using sequence unpacking
for category, amount in transactions:
    if category in expenses_by_category:
        expenses_by_category[category] += amount
    else:
        expenses_by_category[category] = amount

# 3. Print summary table alongside an ASCII bar chart (1 '*' per 10€ spent)
print(f"{'Category':<15} | {'Total':>7} | {'Bar Chart (* = 10€)'}")
print("-" * 50)

for category, total in expenses_by_category.items():
    # Integer division // calculates how many full 10€ blocks were spent
    asterisks_count = total // 10
    bar = "*" * asterisks_count
    print(f"{category:<15} | {total:>5} € | {bar}")

print("\n" + "="*55 + "\n")


# ---------------------------------------------------------------------
# EXERCISE 5: 2D Lists - Cinema Seating Map
# ---------------------------------------------------------------------
print("--- EXERCISE 5: 2D LISTS (CINEMA SEATING MAP) ---\n")

# 4 rows x 5 seats ('O' = Available, 'X' = Occupied)
cinema = [
    ['X', 'O', 'O', 'O', 'X'],
    ['X', 'X', 'O', 'X', 'X'],
    ['O', 'O', 'O', 'O', 'X'],
    ['X', 'X', 'X', 'O', 'O']
]

total_available = 0
max_free_seats = -1
best_row = -1

print("Cinema Seating Map:")
print("       Seat0 Seat1 Seat2 Seat3 Seat4")
print("     " + "-" * 31)

# 1 & 2. Use nested enumerate() loops to print map, count 'O's, and find best row
for row_idx, row in enumerate(cinema):
    row_available = 0
    print(f"Row {row_idx} |", end=" ")
    
    for seat_idx, seat in enumerate(row):
        print(f"  {seat}  ", end=" ")
        if seat == 'O':
            total_available += 1
            row_available += 1
            
    print(f"| ({row_available} available)")
    
    # Keep track of the row with the highest number of available seats
    if row_available > max_free_seats:
        max_free_seats = row_available
        best_row = row_idx

print("     " + "-" * 31)
print(f"Total available seats: {total_available}")
print(f"Row with the highest number of available seats: Row {best_row} ({max_free_seats} seats)\n")

# 3. Book Row 0, Seat 2 by changing its value and verify the update
print("Booking Row 0, Seat 2...")
cinema[0][2] = 'X'

print("\nUpdated Cinema Seating Map:")
for row_idx, row in enumerate(cinema):
    print(f"Row {row_idx}: {row}")

print("\n" + "="*55 + "\n")