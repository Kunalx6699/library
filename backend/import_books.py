import csv
import requests
import random

API_URL = "http://127.0.0.1:5000/api/books"
TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxLCJyb2xlIjoiYWRtaW4iLCJleHAiOjE3NjY5NDk3OTB9.XZFD1_RDsv-ByorHl_rN3jp72_MZJnCumZTuoWrE9CU"

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

def fake_isbn():
    return "978" + "".join(str(random.randint(0, 9)) for _ in range(10))

def get_author(row):
    # Try all possible author key variations
    for key in row.keys():
        if "author" in key.lower():
            value = row.get(key)
            if value and value.strip():
                return value.strip()
    return "Unknown"

with open("books.csv", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    print("Detected columns:", reader.fieldnames)

    for row in reader:
        title = row.get("title")
        if not title or not title.strip():
            print("⚠️ Skipping row (no title):", row)
            continue

        author = get_author(row)
        category = row.get("category") or "General"

        payload = {
            "title": title.strip(),
            "author": author,
            "isbn": fake_isbn(),
            "category": category.strip(),
            "publisher": "Dataset Import",
            "total_quantity": 3
        }

        response = requests.post(API_URL, json=payload, headers=HEADERS)

        if response.status_code in (200, 201):
            print(f"✅ Added: {payload['title']}")
        else:
            print(f"❌ Failed: {payload['title']} → {response.text}")
