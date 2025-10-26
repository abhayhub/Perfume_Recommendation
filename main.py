# Perfume Recommendation System
import csv
import pandas as pd

# Step 1: Create perfume dataset

df = pd.read_excel(r"C:\Users\abhay\OneDrive\Desktop\python practice\PerfumeRecomendation\Perfumedata.xlsx",engine='openpyxl')

# Strip any spaces from column names
df.columns = [col.strip() for col in df.columns]

perfumes = []

# creating a list of perfume name, description and notes for efficient retrieval
for _, row in df.iterrows():
    # Clean name
    name = str(row['Name']).replace('\u202f', ' ').replace('\xa0', ' ').strip()
    
    # Clean notes
    notes_str = str(row['Notes']).replace('\u202f', ' ').replace('\xa0', ' ').strip()

    # Clean Description
    desc = str(row['Description']).replace('\u202f', ' ').replace('\xa0', ' ').strip()
    
    # Handle missing notes
    if notes_str.lower() == 'nan' or not notes_str:
        notes_set = set()
    else:
        notes_set = {note.strip().lower() for note in notes_str.split(',')}
    
    perfumes.append({"name": name, "notes": notes_set, "description" : desc})



# Step 2: Take user input
user_input = input("Enter the perfume notes you like (comma-separated): ").lower().split(",")
user_notes = {note.strip() for note in user_input}

# Step 3: Calculate similarity
recommendations = []
for perfume in perfumes:
    # taking intersection to find out the total count of mathced notes
    match_count = len(user_notes & {n.lower() for n in perfume["notes"]})
    if match_count >= len(user_notes):
        recommendations.append((perfume["name"], perfume["description"] ,match_count))

# Step 4: Sort by best match
recommendations.sort(key=lambda x: x[2], reverse=True)

# Step 5: Show results
if recommendations:
    print("\n✨ Recommended perfumes based on your taste:")
    for name,description, score in recommendations:
        print(f"- {name} Description - {description} (matched {score} note{'s' if score > 1 else ''})")
        
else:
    print("😕 No perfumes found with those notes.")


