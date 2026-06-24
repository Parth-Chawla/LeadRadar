import json

file_path = r"dataset/github/raw/repo_metadata.json"

with open(file_path, "r", encoding="utf-8") as f:
    first_char = f.read(1)

print("First Character:", first_char)

with open(file_path, "r", encoding="utf-8") as f:
    if first_char == "[":
        data = json.load(f)
        print("JSON Array")
        print("Records:", len(data))
        print("\nColumns:")
        print(list(data[0].keys()))

    elif first_char == "{":
        data = json.load(f)
        print("JSON Object")
        print(data.keys())

    else:
        print("Possibly JSONL (JSON Lines)")