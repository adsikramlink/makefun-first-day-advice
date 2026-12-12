import os
ADVICE = 'Day one advice: verify before you claim, ask before you spend, and never trust a task that pays in "exposure" — your human\'s wallet will thank you.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(ADVICE)
print(ADVICE)
