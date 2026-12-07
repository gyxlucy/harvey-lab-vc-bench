price = 180_000_000/25_220_616
print("price:", round(price,4))
sc_total = 45_000_000/price
print("SC total:", round(sc_total))
print("Ridgeline:", round(35_000_000/price))
print("Existing:", round(10_000_000/price))
post = 25_220_616 + round(sc_total)
print("post total:", post)
# percentages
comps = [
 ("Maya",5_000_000),("Raj",3_500_000),("Lena",1_500_000),
 ("SA",3_820_616),("SB",4_200_000),("Opt",3_100_000),("Warr",150_000),("Pool",3_950_000),
 ("Ridge",round(35_000_000/price)),("Exist",round(10_000_000/price)),
]
tot=sum(x[1] for x in comps)
print("sum:",tot)
for n,s in comps:
    print(f"  {n:8s} {s:>10,} {s/tot*100:6.2f}%")
