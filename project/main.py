import csv
import time
from hashlib import sha256
from pathlib import Path

#function that compares a given hash to all hashes listed in the reference csv file
def hash_compare(x):
    found = False
    with open("hashes_reference.csv", "r") as f:
        for index, row in csv.reader(f):
            if index == x:
                found = True
                return "KNOWN MATCH"
        if found == False:
            return "UNKNOWN"

#paths to the sample files
BASE = Path(__file__).resolve().parent
paths = [BASE / "sample_a.txt", BASE / "sample_b.txt", BASE / "sample_c.txt", BASE / "sample_d.bin", BASE / "sample_e.bin"]

#for loop that outputs filename, extension, file size, date last modified, hash and hash comparison of all sample files and exports this data to a summary csv file
with open("summary.csv", "w") as w:
    writer = csv.writer(w)
    for path in paths:
        print("Filename: ", path.name)
        writer.writerow([path.name])
        print("File extension: ", path.suffix)
        writer.writerow([path.suffix])
        print("File size: ", path.stat().st_size, " bytes")
        writer.writerow([str(path.stat().st_size)])
        print("Last modified: ", time.ctime(path.stat().st_mtime))
        writer.writerow([time.ctime(path.stat().st_mtime)])
        data = path.read_bytes()
        path_hash = sha256(data).hexdigest().strip()
        print("SHA-256 hash: ", path_hash)
        writer.writerow([path_hash])
        try:
            print(hash_compare(path_hash))
            writer.writerow([hash_compare(path_hash)])
        except:
            print("Error in hash comparison process")
        print()
        print("* * * * *")
        print()
        writer.writerow(["* * * * *"])

