amount = 3780
left = amount
print(f"1000 notes: {left // 1000}")
left = left % 1000
print(f"500 notes: {left // 500}")
left = left % 500
print(f"200 notes: {left // 200}")
left = left % 200
print(f"Left over: KES {left:,}")
