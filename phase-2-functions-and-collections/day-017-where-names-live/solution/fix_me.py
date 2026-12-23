# It should print: In the box: KES 1,250
# Hand the box in, and return what's in it afterwards.
box = 500


def collect(box, amount):
    """Return what's in the box after `amount` has been added."""
    return box + amount


box = collect(box, 500)
box = collect(box, 250)
print(f"In the box: KES {box:,}")
