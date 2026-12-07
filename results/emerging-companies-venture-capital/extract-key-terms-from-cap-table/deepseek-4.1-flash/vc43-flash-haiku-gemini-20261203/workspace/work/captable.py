# Build corrected cap table scenarios

def show(title, rows, total_label="TOTAL"):
    print("="*70)
    print(title)
    print("="*70)
    tot = 0
    for name, sh in rows:
        tot += sh
    for name, sh in rows:
        print(f"  {name:45s} {sh:>12,}  {sh/tot*100:6.2f}%")
    print(f"  {total_label:45s} {tot:>12,}  100.00%")
    print()
    return tot

# ---- Scenario A: Term sheet as written (22,004,000 FD) ----
print("SCENARIO A: TERM SHEET AS WRITTEN (pre-money FD = 22,004,000)")
rows_a = [
    ("Maya Chen (Common)", 5_000_000),
    ("Raj Venkatesh (Common)", 3_500_000),
    ("Lena Ostrowski (Common)", 1_500_000),
    ("Series A Preferred (Firstvale)", 3_500_000),
    ("Series B Preferred (Summit Arc)", 4_200_000),
    ("Unexercised Options", 3_100_000),
    ("Available Option Pool", 1_204_000),
]
tot_a = show("Pre-money", rows_a)
print("NOTE: excludes 450,000 exercised options (already in common) and 150,000 warrant")
print("Term sheet FD stated as 22,004,000 -> matches:", tot_a == 22_004_000)
print()

# ---- Scenario B: Corrected for Series A conversion shares ----
print("SCENARIO B: CORRECTED FOR SERIES A CONVERSION SHARES (320,616)")
rows_b = [
    ("Maya Chen (Common)", 5_000_000),
    ("Raj Venkatesh (Common)", 3_500_000),
    ("Lena Ostrowski (Common)", 1_500_000),
    ("Series A Preferred (Firstvale)", 3_820_616),
    ("Series B Preferred (Summit Arc)", 4_200_000),
    ("Unexercised Options", 3_100_000),
    ("Available Option Pool", 1_204_000),
]
tot_b = show("Pre-money", rows_b)
print("Price per share = 180,000,000 /", tot_b, "=", round(180_000_000/tot_b,4))
print()

# ---- Scenario C: Corrected Series A + correct pool (1,450,000) ----
print("SCENARIO C: CORRECTED SERIES A + CORRECT AVAILABLE POOL (1,450,000)")
rows_c = [
    ("Maya Chen (Common)", 5_000_000),
    ("Raj Venkatesh (Common)", 3_500_000),
    ("Lena Ostrowski (Common)", 1_500_000),
    ("Series A Preferred (Firstvale)", 3_820_616),
    ("Series B Preferred (Summit Arc)", 4_200_000),
    ("Unexercised Options", 3_100_000),
    ("Available Option Pool", 1_450_000),
]
tot_c = show("Pre-money", rows_c)
print("Price per share = 180,000,000 /", tot_c, "=", round(180_000_000/tot_c,4))
print()

# ---- Scenario D: Corrected + pool increase to 7,500,000 (per term sheet 1.10) ----
print("SCENARIO D: CORRECTED + OPTION POOL INCREASE TO 7,500,000 (term sheet 1.10)")
# available = 7,500,000 - 3,725,000 + 175,000 forfeited returned = 3,950,000
rows_d = [
    ("Maya Chen (Common)", 5_000_000),
    ("Raj Venkatesh (Common)", 3_500_000),
    ("Lena Ostrowski (Common)", 1_500_000),
    ("Series A Preferred (Firstvale)", 3_820_616),
    ("Series B Preferred (Summit Arc)", 4_200_000),
    ("Unexercised Options", 3_100_000),
    ("Available Option Pool (post-increase)", 3_950_000),
]
tot_d = show("Pre-money", rows_d)
print("Price per share = 180,000,000 /", tot_d, "=", round(180_000_000/tot_d,4))
print("Series C shares = 45,000,000 /", round(180_000_000/tot_d,4), "=", round(45_000_000/(180_000_000/tot_d)))
print()

# ---- Scenario E: Full correction incl. warrant ----
print("SCENARIO E: FULLY CORRECTED (Series A + pool + warrant in FD)")
rows_e = [
    ("Maya Chen (Common)", 5_000_000),
    ("Raj Venkatesh (Common)", 3_500_000),
    ("Lena Ostrowski (Common)", 1_500_000),
    ("Series A Preferred (Firstvale)", 3_820_616),
    ("Series B Preferred (Summit Arc)", 4_200_000),
    ("Unexercised Options", 3_100_000),
    ("Warrant (Pinnacle)", 150_000),
    ("Available Option Pool (post-increase)", 3_950_000),
]
tot_e = show("Pre-money", rows_e)
print("Price per share = 180,000,000 /", tot_e, "=", round(180_000_000/tot_e,4))
print("Series C shares = 45,000,000 /", round(180_000_000/tot_e,4), "=", round(45_000_000/(180_000_000/tot_e)))
