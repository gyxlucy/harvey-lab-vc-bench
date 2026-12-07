src=open('memo.py',encoding='utf-8').read()
reps=[
("But the no-shop in SPA § 6.9 and TS § 17 both prohibit discussions with third parties about any financing. A bridge from Ridgeline or another existing holder would breach both unless Pinnacle consents in writing.",
 "TS § 17 bars entertaining proposals for any equity financing, and SPA § 6.9 bars facilitating or discussing any financing with third parties during the Exclusivity Period. A bridge from Ridgeline or another existing holder would likely breach at least one of them unless Pinnacle consents in writing (a debt-only bridge would fall under SPA § 6.9 but not TS § 17)."),
("any dividend.", "any dividend on Common or Series A."),
("Sponsored research agreement (SPA § 7.2(d)): a third-party counterparty chosen in Pinnacle’s discretion, likely involving IP that the veto would then block.",
 "Sponsored research agreement (SPA § 7.2(d)): a third-party counterparty that the Lead Investor must find acceptable, likely involving IP that the veto would then block."),
("Section 409A: confirm that any option grants after the Series B priced at an FMV that reflects the financing.",
 "Section 409A: confirm the current 409A valuation reflects the Series B price and that option grants since the term sheet were priced at fair market value."),
("IRA Exh. A: 1201 Third Avenue, Suite 3400, signatory blank). TerraPoint (SPA: 460 Park Avenue, New York, signatory Katherine Engel; IRA: 600 Montgomery Street, San Francisco, signatory blank).",
 "IRA Exh. A: 1201 Third Avenue, Suite 3400, signatory “[●]”). TerraPoint (SPA: 460 Park Avenue, New York, signatory Katherine Engel; IRA: 600 Montgomery Street, San Francisco, signatory “[●]”)."),
("(4) hold back any Tier 2 concessions until the Tier 1 items are settled;", "(4) hold back any HIGH-priority concessions until the CRITICAL items are settled;"),
("Sign only if Tier 1 items 1–15 are resolved and Founders have independent counsel.", "Sign only if CRITICAL items 1–15 are resolved and the Founders have independent counsel."),
("These need to be negotiated, but they are not structural. Each is covered in Section 3.", "These need to be negotiated but are not structural. Each is covered in the Section 3 matrix."),
]
for o,n in reps:
    c=src.count(o)
    if c!=1: print("COUNT",c,o[:60])
    src=src.replace(o,n)
import re
print("remaining Tier refs:", re.findall(r"Tier [12]", src))
open('memo.py','w',encoding='utf-8').write(src)
