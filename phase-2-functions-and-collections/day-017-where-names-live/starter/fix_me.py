# It should print: In the box: KES 1,250
# Hand the box in, and return what's in it afterwards.
box = 500


def collect(amount):
    """Return what's in the box after `amount` has been added."""
    box = box + amount


collect(500)
collect(250)
print(f"In the box: KES {box:,}")
