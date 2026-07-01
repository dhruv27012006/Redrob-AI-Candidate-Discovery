input_file = "data/candidates.jsonl"
output_file = "data/candidates_100.jsonl"

with open(input_file, "r", encoding="utf-8") as infile:
    lines = infile.readlines()

with open(output_file, "w", encoding="utf-8") as outfile:
    outfile.writelines(lines[:100])

print("Created candidates_100.jsonl with", len(lines[:100]), "candidates.")
