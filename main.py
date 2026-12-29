import os

ENTRY = "I locked myself inside because every time we go out together, you abandon me in a taxi, bury me in the sofa, or leave me in last Tuesday's jeans like I'm some kind of pocket archaeology project."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("Wrote entry to /output/entry.txt")

if __name__ == "__main__":
    main()
