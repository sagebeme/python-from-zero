members = ["Atieno", "Ouma", "Njerri", "Kevin", "Halima", "Baraka"]

# 1. Musa joins, at the end.
members.append("Musa")
# 2. Baraka leaves.
members.remove("Baraka")
# 3. Njerri is spelled wrong. Put "Njeri" in the same place.
members[2] = "Njeri"
# 4. Print the list.
print(members)
