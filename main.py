import os
ENTRY=("Junk Drawer Amnesty Day: Open it, hold up one useless thing, "
"pardon it aloud, and let it stay another year—no explanation required.")
OUTPUT_PATH="/output/entry.txt"
def entry_length():
    return len(ENTRY.encode("utf-8"))
def holiday_name():
    return ENTRY.split(":",1)[0]
def ritual():
    return ENTRY.split(":",1)[1].strip()
def write_entry(path=OUTPUT_PATH):
    os.makedirs(os.path.dirname(os.path.abspath(path)),exist_ok=True)
    with open(path,"w",encoding="utf-8") as f:
        f.write(ENTRY)
if __name__=="__main__":
    write_entry(os.environ.get("ENTRY_OUTPUT",OUTPUT_PATH))
