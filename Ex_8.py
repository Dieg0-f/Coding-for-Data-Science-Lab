# =====================================================================
# CODING FOR DATA SCIENCE AND ANALYTICS
# Exercise Session 8: Pandas and Regular Expressions - Solutions
# =====================================================================

import pandas as pd
from sklearn.datasets import load_iris
import re
from collections import Counter


# ---------------------------------------------------------------------
# EXERCISE 1: Iris Dataset - Data Exploration
# ---------------------------------------------------------------------
print("--- EXERCISE 1: IRIS DATASET - DATA EXPLORATION ---\n")

# Load the Iris dataset as a Pandas DataFrame.
# Each row represents a flower, and target identifies its species.
iris = load_iris(as_frame=True)
df = iris.frame

# 1. Display the first five observations.
# head() returns the first five rows by default.
print("First five observations:")
print(df.head())

# 2. Determine the number of rows and columns.
# shape returns a tuple: (number of rows, number of columns).
print(f"\nNumber of rows: {df.shape[0]}")
print(f"Number of columns: {df.shape[1]}")

# 3. Inspect the data types and the number of non-missing values.
# info() prints the summary directly, so no additional print() is needed.
print("\nDataset information:")
df.info()

# 4. Select only the two columns related to petal measurements.
# A list of column names inside square brackets returns a DataFrame.
petals = df[["petal length (cm)", "petal width (cm)"]]
print("\nPetal measurements:")
print(petals)

# 5. Compute descriptive statistics for the four measurement columns.
# iloc[:, 0:4] selects all rows and columns at positions 0, 1, 2 and 3.
# Exclude target because it represents a category, not a measurement.
print("\nDescriptive statistics:")
print(df.iloc[:, 0:4].describe())

# 6. Display the five observations with the longest petals.
# Sort from the largest to the smallest petal length, then use head().
longest_petals = df.sort_values(by="petal length (cm)", ascending=False)
print("\nFive observations with the longest petals:")
print(longest_petals.head())

print("\n" + "="*55 + "\n")


# ---------------------------------------------------------------------
# EXERCISE 2: Iris Dataset - Filtering and Feature Engineering
# ---------------------------------------------------------------------
print("--- EXERCISE 2: IRIS DATASET - FILTERING AND FEATURE ENGINEERING ---\n")

# Continue working with df from Exercise 1.

# PART A: Boolean Indexing

# 1. Select flowers with a petal length greater than 4 cm.
# The comparison returns a Boolean Series with one value per row.
# Boolean indexing keeps only rows for which the condition is True.
condition = df["petal length (cm)"] > 4
long_petals = df[condition]

print("Flowers with a petal length greater than 4 cm:")
print(long_petals)
print("Number of selected flowers:", long_petals.shape[0])

# 2. Select flowers satisfying both conditions.
# Use & instead of and to combine Boolean Series element by element.
# Enclose each comparison in parentheses.
filtered_df = df[
    (df["petal length (cm)"] > 4) &
    (df["sepal width (cm)"] < 3)
]

print("\nFlowers satisfying both conditions:")
print(filtered_df)
print("Number of selected flowers:", filtered_df.shape[0])

# PART B: Feature Engineering

# 1. Create a column containing the petal length-to-width ratio.
# Pandas divides the two Series element by element without a for loop.
df["petal_ratio"] = df["petal length (cm)"] / df["petal width (cm)"]

print("\nDataFrame with petal_ratio:")
print(df.head())

# 2. Calculate the mean petal length of the entire dataset.
mean_petal_length = df["petal length (cm)"].mean()
print(f"\nMean petal length: {mean_petal_length:.3f} cm")

# Create a Boolean column: True if above the mean, False otherwise.
df["long_petal"] = df["petal length (cm)"] > mean_petal_length

print("\nDataFrame with long_petal:")
print(df.head())

# 3. Sort by petal_ratio in descending order.
# sort_values() returns a sorted DataFrame without modifying df.
sorted_df = df.sort_values(by="petal_ratio", ascending=False)

print("\nDataFrame sorted by petal_ratio:")
print(sorted_df)

# ALTERNATIVE: Create long_petal using apply() and lambda.
# apply() calls the lambda function on each element of the Series.
# Both approaches produce the same Boolean column.
df["long_petal"] = df["petal length (cm)"].apply(
    lambda x: True if x > mean_petal_length else False
)

print("\nAlternative solution using apply() and lambda:")
print(df.head())

print("\n" + "="*55 + "\n")


# ---------------------------------------------------------------------
# EXERCISE 3: Iris Dataset - Comparing Species
# ---------------------------------------------------------------------
print("--- EXERCISE 3: IRIS DATASET - COMPARING SPECIES ---\n")

# Continue working with df from the previous exercises.

# 1. Map numerical labels to their corresponding species names.
# map() uses the dictionary to replace each value in the target Series.
species_mapping = {
    0: "setosa",
    1: "versicolor",
    2: "virginica"
}

df["species"] = df["target"].map(species_mapping)

print("DataFrame with species names:")
print(df.head())

# 2. Calculate the mean of the four original measurements for each species.
# Select only the original features, excluding target and new columns.
features = [
    "sepal length (cm)",
    "sepal width (cm)",
    "petal length (cm)",
    "petal width (cm)"
]

# groupby() divides rows into groups according to the species.
# mean() computes the average of each selected feature within each group.
species_means = df.groupby(df["species"])[features].mean()

print("\nMean measurements by species:")
print(species_means)

# 3. Count the observations belonging to each species.
# count() counts non-missing values. Since target has no missing values,
# this gives the number of flowers in each group.
species_counts = df["target"].groupby(df["species"]).count()

print("\nNumber of observations by species:")
print(species_counts)

# 4. Identify the species with the highest mean petal length.
petal_means = species_means["petal length (cm)"]

# idxmax() returns the index label of the maximum value (the species).
# max() returns the maximum numerical value itself.
largest_species = petal_means.idxmax()

print(f"\nSpecies with the highest mean petal length: {largest_species}")
print(f"Mean petal length: {petal_means.max():.3f} cm")

# 5. Rank the species by mean petal length in descending order.
species_ranking = petal_means.sort_values(ascending=False)

print("\nSpecies ranking by mean petal length:")
print(species_ranking)

print("\n" + "="*55 + "\n")


# ---------------------------------------------------------------------
# EXERCISE 4: Regular Expressions - Product Code Validation
# ---------------------------------------------------------------------
print("--- EXERCISE 4: PRODUCT CODE VALIDATION ---\n")

codes = [
    "AB-1234", "CD-5678-X", "EF-9999-Y",
    "ab-1234", "ABC-1234", "AB-123",
    "AB-12345", "GH-7890-Z", "XY-0000"
]

# 1 & 2. Define a regular expression and validate the entire string.
def validate_code(code):
    """Returns True if the product code matches the required format."""

    # [A-Z]{2}  : exactly two uppercase letters
    # -         : a literal hyphen
    # [0-9]{4}  : exactly four digits
    # (-[XY])?  : an optional hyphen followed by either X or Y
    # Parentheses group the suffix, and ? makes the whole group optional.
    pattern = r"[A-Z]{2}-[0-9]{4}(-[XY])?"

    # fullmatch() returns a match object if the entire string matches,
    # or None otherwise. bool() converts the result to True or False.
    return bool(re.fullmatch(pattern, code))

# Test the function on all the given product codes.
print("Product code validation:")
for code in codes:
    print(f"{code}: {validate_code(code)}")

# 3. Keep only the codes for which validate_code() returns True.
valid_codes = [code for code in codes if validate_code(code)]

print("\nValid product codes:")
print(valid_codes)

print("\n" + "="*55 + "\n")


# ---------------------------------------------------------------------
# EXERCISE 5: Regular Expressions - Password Strength Checker
# ---------------------------------------------------------------------
print("--- EXERCISE 5: PASSWORD STRENGTH CHECKER ---\n")

passwords = [
    "Hello123!", "hello123!", "HELLO123!",
    "HelloWorld!", "Hello123", "Python2026@"
]

# 1. Define a separate regular expression for each requirement.
def validate_password(password):
    """Returns True if the password satisfies all four requirements."""

    # search() looks for a match anywhere in the string.
    # A single matching character is enough for each condition.
    has_uppercase = bool(re.search(r"[A-Z]", password))
    has_lowercase = bool(re.search(r"[a-z]", password))
    has_digit = bool(re.search(r"\d", password))

    # Inside a character class, characters such as * and $ are literal.
    has_special = bool(re.search(r"[!@#$%^&*]", password))

    # 2. Combine the Boolean conditions using and.
    # All four conditions must be True for the password to be valid.
    return has_uppercase and has_lowercase and has_digit and has_special

# 3. Test the function on all the given passwords.
print("Password validation:")
for password in passwords:
    print(f"{password}: {validate_password(password)}")

print("\n" + "="*55 + "\n")


# ---------------------------------------------------------------------
# EXERCISE 6: Text Analysis - Word Frequency
# ---------------------------------------------------------------------
print("--- EXERCISE 6: TEXT ANALYSIS - WORD FREQUENCY ---\n")

text = """
The company reported strong sales in October.
Sales increased in Europe, while sales in Asia declined.
The company expects strong demand in November.
Demand and sales remain the main indicators.
"""

# 1. Convert the text to lowercase so that Sales and sales are counted
# as the same word.
text = text.lower()

# 2. Extract words using re.split().
# [^a-z] matches any character that is not a lowercase ASCII letter.
# + matches one or more occurrences of the previous pattern.
# Spaces, punctuation and other non-letter characters become separators.
words = re.split(r"[^a-z]+", text)

# 3. Remove empty strings, which may occur at the start or end of the text.
words = [word for word in words if word != ""]

print("Extracted words:")
print(words)

# Counter creates a dictionary-like object mapping words to frequencies.
word_counts = Counter(words)

print("\nWord frequencies:")
print(word_counts)

# 4. Display the five most frequent words.
# most_common(5) returns a list of (word, count) tuples.
top_five = word_counts.most_common(5)

print("\nFive most frequent words:")
for word, count in top_five:
    print(f"{word:<15}: {count}")

# ALTERNATIVE: Use sorted() and lambda instead of most_common().
# items() returns (word, count) pairs. The lambda selects the count
# at position 1 as the sorting criterion.
sorted_counts = sorted(word_counts.items(), key=lambda x: x[1], reverse=True)

print("\nAlternative solution using sorted() and lambda:")
print(sorted_counts[:5])

# BONUS: Remove stop words and repeat the frequency analysis.
# Stop words are common words that often provide little information
# about the main topic of a text.
stop_words = ["the", "in", "and", "a", "of", "while"]

# Keep only words that do not appear in the stop_words list.
filtered_words = [word for word in words if word not in stop_words]
filtered_counts = Counter(filtered_words)

print("\nFive most frequent words after stop word removal:")
for word, count in filtered_counts.most_common(5):
    print(f"{word:<15}: {count}")

# Discussion: words such as sales, company and demand are now more
# prominent, making the financial topic easier to identify.

print("\n" + "="*55 + "\n")
