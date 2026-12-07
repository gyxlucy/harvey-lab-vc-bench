src=open('memo.py',encoding='utf-8').read()
reps=[
("""    ["C. SPA § 2.4 protection honored at $3.27", "≈ $3.07", "≈ 8,482,000", "≈ 32.4M", "26.55%", "≈ 19.1%", "Price true-up that Pinnacle could demand"],""",
 """    ["C. SPA § 2.4 read literally (Series B keeps 26.55% post-closing, incl. pool)", "≈ $3.00", "≈ 8,674,000", "≈ 32.67M", "26.55%", "≈ 18.98%", "Same economics as B. § 2.4 and the TS point to $3.00, not $3.27"],"""),
('"+715,597 shares to Series B vs. A"', '"+715,597 shares to Series B relative to A"'),
("""para("Our position should be: $3.27 on 22.0M pre-money shares;""", """para("Scenario C matters: the SPA’s own § 2.4 protection, applied literally, produces the same price as the term sheet’s pool-in-pre-money language. The $3.27 price is consistent only with Scenario A′ (pool outside the price), which is the reading of § 3.3 and contradicts § 2.4. The drafts must pick one.", italic=True, size=9)
para("Our position should be: $3.27 on 22.0M pre-money shares;"""),
("Non-cumulative, declared-only. Delete compounding, the junior-dividend block, and cash-on-conversion.",
 "Non-cumulative, declared-only. Delete compounding and cash-on-conversion; keep TS parity language for Common dividends."),
('["5", "$1.53", "$12.20M", "Preference ≈ $51.2M before any other class"]',
 '["5", "$1.53", "$12.20M", "1.5x preference plus accrued ≈ $51.2M, before any other class"]'),
("It is also a potential IPO impediment that Pinnacle will not have to bear.",
 "It is also a potential IPO impediment, and the cost falls on the Company rather than on the investor."),
("Pinnacle holds 69.2% of the Series B and therefore controls each of these.",
 "Pinnacle holds 69.2% of the Series B and therefore controls the Series B vote on each of these."),
("Indemnity by the operating company is atypical for a priced preferred financing. Whatever the market, the proposed package is not one we would recommend.",
 "Company-level indemnity is atypical in a priced preferred financing, and the proposed package goes well beyond what we would recommend under any market view."),
("Charter § 4.3.4 requires Series A majority consent to any charter amendment that adversely affects Series A.",
 "The existing Series A protective provision (the prior charter is not in the package; draft Charter § 4.3.4 carries the same concept) requires Series A majority consent to any charter amendment that adversely affects Series A."),
("Note also that TS § 18 makes Graystone’s $75,000 cap binding regardless of Closing, while SPA § 6.10 says the Company bears its own costs if Closing does not occur. That is favorable to the Company, and we should not raise it.",
 "Note also that TS § 18 makes the Graystone payment obligation binding on signing and does not expressly condition it on Closing, while SPA § 6.10 says the Company bears its own costs if Closing does not occur. The SPA position is favorable to the Company, but Graystone may cite TS § 18, so we should be prepared for that point."),
("Section 83(b) elections must be filed within 30 days of Closing.",
 "Section 83(b) elections must be filed within 30 days of the transfer; IRA § 9.4 ties that period to Closing, and the Founders need their own tax advice."),
("The drafts make the Series B’s conversion decision irrelevant below roughly $182M, because the preference plus accrued dividends (about $6.08 per share) exceeds the as-converted value.",
 "The Series B does not convert until an exit of roughly $164M on our share count (about $182M on the cap table’s 29.95M count), because its preference plus accrued dividends (about $6.08 per share at year four) exceeds its as-converted value below that level."),
("Form of IRA amendment: Pinnacle plus Cascadia control 66% of Registrable Securities; IRA § 11.1 amendments need only a majority of Registrable Securities. Confirm the Company’s position on who can amend.",
 "IRA amendment mechanics: Pinnacle and Cascadia together hold about 69% of Registrable Securities, and IRA § 11.1 requires a majority of Registrable Securities held by Investors plus the Company and a majority of Key Holder Common. Confirm the Company’s position on who can amend."),
('["The SPA is “Series B … reflect[ing] … the Schedule of Purchasers.”", "Schedule of Purchasers is consistent with TS § 2 and § 3, subject to the pricing point in Section 4.5."],',
 '["“Standard protective provisions, information rights, ROFR and co-sale provisions, and registration rights.”", "Not standard as to protective provisions (Section 4.11). Information rights exceed TS § 11 (monthly reporting). ROFR and pre-emptive rights exceed TS § 12 (Section 5)."],'),
("(5) do not concede anything that the Company would have to bear for the Founders’ personal benefit.",
 "(5) do not accept Company-level costs in exchange for terms that benefit the Founders or investors individually."),
]
for old,new in reps:
    n=src.count(old)
    if n!=1: print("COUNT",n,":", old[:70])
    src=src.replace(old,new,1)
open('memo.py','w',encoding='utf-8').write(src)
print("patched")
