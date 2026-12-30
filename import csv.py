import csv

cards = [
    ("TESTE",
     "TESTE",
     "TESTE"),
    
    ("TESTE",
     "TESTE",
     "TESTE")
    
]

csv_filename = r"C:\Users\rafael6barbosa\Desktop\Ferramentas_Estudo\flashcards-html\pyspark_flashcards_50.csv"
with open(csv_filename, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file, delimiter=",", quoting=csv.QUOTE_MINIMAL)
    writer.writerow(["front", "back", "tags"])
    for front, back, tags in cards:
        writer.writerow([front, back, tags])

print(f"Created CSV with {len(cards)} rows.")