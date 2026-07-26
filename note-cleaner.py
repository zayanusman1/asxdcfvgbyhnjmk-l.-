n = int(input("how many characters to preview?"))
file = open("Bucket-list.txt","r")
print(file.read(n))
file.close()
print()
file = open("bucket-list.txt", "r")
lines = file.readlines()
file.close()
print("Total Lines:", len(lines))
for i in range(len(lines)):
    print(i + 1, "->", lines[i].strip())
print()
word = input(" skip Lines starting with:")
file= open("Bucket-list.txt", "r")
for line in file:
    if line.startswith(word):
        print("skipping line:", line.strip())
    else:
        print("Keeping line:", line.strip())
file.close()
print()
file = open("Bucket-list.txt", "r")
lines = file.readlines()
file.close()
out = open("odd-lines.txt", "w")
for i in range(0, len(lines), 2):
    out.write(lines[i])
out.close()
print("Odd lines written to odd-lines.txt")