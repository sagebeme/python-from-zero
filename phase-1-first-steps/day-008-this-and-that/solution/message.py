# Ask for a message. Does it look like an M-Pesa payment?
# It has "confirmed" and "you have received" in it, in capitals or not.
message = input("Paste the message: ").lower()
if "confirmed" in message and "you have received" in message:
    print("This looks like a payment.")
else:
    print("This isn't a payment.")
