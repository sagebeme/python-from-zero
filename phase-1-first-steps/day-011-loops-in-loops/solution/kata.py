members = 4
handshakes = 0
for first in range(1, members + 1):
    for second in range(first + 1, members + 1):
        print(f"{first} and {second}")
        handshakes += 1
print(f"{handshakes} handshakes")
