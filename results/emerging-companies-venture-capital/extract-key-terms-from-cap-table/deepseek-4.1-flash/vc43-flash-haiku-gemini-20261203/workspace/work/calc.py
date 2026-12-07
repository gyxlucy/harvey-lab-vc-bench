print("=== Series A ===")
print("Term sheet Series A:", 3_500_000)
print("COI Series A:", 3_820_616)
print("Diff:", 3_820_616 - 3_500_000)

print()
print("=== Fully diluted (term sheet basis) ===")
fd_ts = 10_000_000 + 3_500_000 + 4_200_000 + 3_100_000 + 1_204_000
print("Term sheet FD:", fd_ts)

print()
print("=== Fully diluted (corrected Series A) ===")
fd_corr = 10_000_000 + 3_820_616 + 4_200_000 + 3_100_000 + 1_204_000
print("Corrected FD (Series A fix only):", fd_corr)

print()
print("=== Price per share ===")
print("Term sheet: 180M/22,004,000 =", round(180_000_000/22_004_000, 4))
print("Corrected: 180M/22,324,616 =", round(180_000_000/22_324_616, 4))

print()
print("=== Option pool ===")
print("Term sheet available pool:", 1_204_000)
print("Cap table available pool:", 1_275_000)
print("EIP available pool:", 1_450_000)
print("5,000,000 - 3,725,000 =", 5_000_000-3_725_000)
print("5,000,000 - 3,725,000 + 175,000 =", 5_000_000-3_725_000+175_000)

print()
print("=== 409A FD ===")
fd_409a = 10_450_000 + 3_500_000 + 4_200_000 + 150_000 + 3_100_000 + 1_275_000
print("409A FD:", fd_409a)
fd_409a_corr = 10_450_000 + 3_820_616 + 4_200_000 + 150_000 + 3_100_000 + 1_450_000
print("409A FD corrected:", fd_409a_corr)

print()
print("=== Series C with pool increase ===")
print("New available pool (no forfeit return):", 7_500_000-3_725_000)
print("New available pool (with forfeit return):", 7_500_000-3_725_000+175_000)
fd_pool_ts = 10_000_000 + 3_500_000 + 4_200_000 + 3_100_000 + 3_775_000
print("FD with pool increase (term sheet Series A):", fd_pool_ts)
fd_pool_corr = 10_000_000 + 3_820_616 + 4_200_000 + 3_100_000 + 3_775_000
print("FD with pool increase (corrected Series A):", fd_pool_corr)
print("Price: 180M/", fd_pool_ts, "=", round(180_000_000/fd_pool_ts,4))
print("Price: 180M/", fd_pool_corr, "=", round(180_000_000/fd_pool_corr,4))
print("Shares: 45M/", round(180_000_000/fd_pool_ts,4), "=", round(45_000_000/(180_000_000/fd_pool_ts)))
print("Shares: 45M/", round(180_000_000/fd_pool_corr,4), "=", round(45_000_000/(180_000_000/fd_pool_corr)))

print()
print("=== Series C liquidation preference ===")
print("1.5 x 8.18 =", 1.5*8.18)

print()
print("=== Drag-along threshold ===")
sa = 3_500_000*3.00
sb = 4_200_000*6.00
sc = 5_500_000*12.27
print("Series A LP:", sa)
print("Series B LP:", sb)
print("Series C LP:", sc)
print("Total:", sa+sb+sc)
print("3x:", 3*(sa+sb+sc))
sa_corr = 3_820_616*3.00
print("Series A LP corrected:", sa_corr)
print("Total corrected:", sa_corr+sb+sc)
print("3x corrected:", 3*(sa_corr+sb+sc))

print()
print("=== 409A breakpoint ===")
print("409A breakpoint 1:", 10_500_000+25_200_000)
print("Corrected:", 3_820_616*3.00+25_200_000)

print()
print("=== Series C ownership ===")
print("5,500,000/(22,004,000+5,500,000) =", round(5_500_000/(22_004_000+5_500_000)*100,2),"%")
print("45M/225M =", round(45/225*100,2),"%")

print()
print("=== Series C shares at 8.18 ===")
print("45M/8.18 =", round(45_000_000/8.18,2))
print("Ridgeline 35M/8.18 =", round(35_000_000/8.18,2))
print("Existing 10M/8.18 =", round(10_000_000/8.18,2))

print()
print("=== Post-money check ===")
print("180M + 45M =", 180_000_000+45_000_000)
