# Liquidation waterfall analysis
# Series C: 1.5x = $12.27/share, first, non-participating
# Series A & B: 1x pari passu, second, non-participating
# Common: third

SA_sh = 3_820_616   # corrected
SB_sh = 4_200_000
SC_sh = 5_500_000   # term sheet
SA_lp = SA_sh * 3.00
SB_lp = SB_sh * 6.00
SC_lp = SC_sh * 12.27
print("Series A LP (corrected):", f"${SA_lp:,.0f}")
print("Series B LP:", f"${SB_lp:,.0f}")
print("Series C LP:", f"${SC_lp:,.0f}")
print("Total pref:", f"${SA_lp+SB_lp+SC_lp:,.0f}")
print()

# Common shares (as-converted) for participation
common = 10_000_000 + 450_000  # founders + exercised options
# as-converted total if all convert
total_asconv = common + SA_sh + SB_sh + SC_sh + 3_100_000 + 150_000  # + options + warrant
print("Common (founders+exercised):", f"{common:,}")
print("Total as-converted (incl options/warrant):", f"{total_asconv:,}")
print()

def waterfall(proceeds, label):
    print(f"--- {label}: ${proceeds:,.0f} ---")
    rem = proceeds
    # Series C first
    sc_pay = min(rem, SC_lp)
    rem -= sc_pay
    print(f"  Series C (1.5x): ${sc_pay:,.0f}  (per sh ${sc_pay/SC_sh:.2f})")
    # Series A & B pari passu
    ab_total = SA_lp + SB_lp
    ab_pay = min(rem, ab_total)
    rem -= ab_pay
    if ab_total > 0:
        sa_pay = ab_pay * (SA_lp/ab_total)
        sb_pay = ab_pay * (SB_lp/ab_total)
    else:
        sa_pay = sb_pay = 0
    print(f"  Series A (1x): ${sa_pay:,.0f}  (per sh ${sa_pay/SA_sh:.2f})")
    print(f"  Series B (1x): ${sb_pay:,.0f}  (per sh ${sb_pay/SB_sh:.2f})")
    # Common
    print(f"  Common residual: ${rem:,.0f}  (per sh ${rem/common:.2f})")
    print()

for p in [50_000_000, 100_000_000, 150_000_000, 200_000_000, 225_000_000, 300_000_000, 400_000_000]:
    waterfall(p, f"Exit ${p/1e6:.0f}M")

# Conversion indifference for Series C
# Series C converts if as-converted value > LP
# as-converted fraction of Series C = SC_sh / total_asconv
frac_sc = SC_sh / total_asconv
print("Series C as-converted fraction:", round(frac_sc*100,2),"%")
# indifference: frac_sc * P = SC_lp  -> P = SC_lp/frac_sc
print("Series C conversion indifference point: $", f"{SC_lp/frac_sc:,.0f}")
frac_sa = SA_sh/total_asconv
print("Series A as-converted fraction:", round(frac_sa*100,2),"%")
print("Series A indifference: $", f"{SA_lp/frac_sa:,.0f}")
frac_sb = SB_sh/total_asconv
print("Series B as-converted fraction:", round(frac_sb*100,2),"%")
print("Series B indifference: $", f"{SB_lp/frac_sb:,.0f}")
