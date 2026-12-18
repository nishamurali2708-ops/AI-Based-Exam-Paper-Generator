import pandas as pd

# Load the question dataset
data = pd.read_csv("questions.csv")

print("Original Dataset:")
print(data)

# Remove duplicate rows
data = data.drop_duplicates()

# Remove empty values
data = data.dropna()

# Remove extra spaces
for column in data.select_dtypes(include="object").columns:
    data[column] = data[column].str.strip()

print("\nPreprocessed Dataset:")
print(data)

# Save cleaned data
data.to_csv("cleaned_questions.csv", index=False)