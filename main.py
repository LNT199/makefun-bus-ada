# Print the bus's one-sentence excuse and save it to /output/entry.txt when possible.
excuse = "I did stop, Daniel—ten metres past you, because yesterday you shoved ahead of Ada; today Ada boarded first, filled my last space, and mouthed 'your turn to wait' through my window."
print(excuse)

# Best effort: write the judged entry file when /output exists.
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(excuse)
except OSError:
    pass
