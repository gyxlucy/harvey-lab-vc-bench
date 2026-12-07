---
title: "PRIVILEGED AND CONFIDENTIAL — ATTORNEY WORK PRODUCT — MEMORANDUM"
---

|  |  |
|---|---|
| **TO:** | Sarah Chen, Partner |
| **FROM:** | [Associate] |
| **CC:** | [File — Nextera Biosciences Series A] |
| **DATE:** | [●] February 2025 (facts current through February 10, 2025, the latest-dated source document) |
| **RE:** | Nextera Biosciences, Inc. — IP chain of title, patent status, open-source exposure, and closing risk for the Cascade Series A; draft Omnibus IP Assignment Agreement |

# 1. Bottom line

1. **The Company does not hold clean record or contractual title to its core technology today.** No document in the file presently assigns to Nextera the SynthOS prototype algorithms that Dr. Narayanan developed before incorporation. Marcus Yeh's pre-April 2023 architecture work is not assigned by his CIIAA and may belong to his former employer, Helix Dynamics. Rajiv Kapoor's UI/UX designs were made under a "work made for hire" clause that very likely does not work for software-type design. VossFold's original code belongs to Dr. Voss under an irrevocable MIT grant, not to the Company.

2. **Patent priority on the first provisional (No. 63/589,214) is lost.** The 12-month deadline (October 18, 2024) passed, and the outer 14-month restoration limit under 37 C.F.R. § 1.78(b) (December 18, 2024) has also passed. Nothing in the file shows a non-provisional was filed. This cannot be cured by petition. It must be disclosed.

3. **The second provisional (No. 63/612,887) can still be saved, but only for a short window.** Its 12-month date was January 8, 2025, and it has passed without a filing. Restoration under § 1.78(b) requires a non-provisional and an unintentional-delay statement by **March 8, 2025** (a Saturday). We should file by **Friday, March 7**, and not rely on the weekend roll-forward.

4. **Open-source exposure is material.** Three GPL v3 libraries (BioSeqTools, EnzymeGraph, PathwaySolver) are statically linked into the compiled platform binary. PathwaySolver is called directly by Dr. Narayanan's proprietary algorithms. Any distribution of that binary, including on-premises or licensed deployments, is a conveyance that would require source disclosure under GPL v3 § 6 for the combined work. We cannot give the Term Sheet § 8.3 compliance representation as drafted.

5. **The Term Sheet's closing deliverable date is internally inconsistent.** Fifteen business days before the March 31 closing is **Monday, March 10**. The Term Sheet § 6.4 and the Ridgeline letter both use **March 15, which is a Saturday**. We should target **March 7** for all four executed agreements and ask Ridgeline to confirm in writing.

6. **Recommendation.** The attached omnibus agreement should be circulated to the four assignors and to Ridgeline as soon as the Annex facts are confirmed. Closing should be conditioned on (a) the four assignments, (b) a Whitfield quitclaim or release and a Helix quitclaim, or (c) investor acceptance of a specific indemnity and escrow. The patent and open-source items must be disclosed to Cascade now, not at closing. We should not give a legal opinion on IP title (Term Sheet § 6.1(b)).

# 2. Deadlines and key dates

Dates are computed by us. Please check before they go to the client.

| Date | Event | Source / computation | Status |
|---|---|---|---|
| Oct 18, 2024 (Fri) | 12-month deadline for '214 non-provisional and Paris priority | 35 U.S.C. § 119(e)(1); Paris Convention Art. 4 | **Passed; not filed** |
| Dec 18, 2024 (Wed) | Outer restoration limit for '214 (14 months) | 37 C.F.R. § 1.78(b) | **Passed; priority cannot be restored** |
| Jan 8, 2025 (Wed) | 12-month deadline for '887 non-provisional | 35 U.S.C. § 119(e)(1) | **Passed; not filed** (Narayanan memo, Feb 5) |
| Feb 12–14 | Instruct Thorngate; decide on immediate filings; start Whitfield/Helix outreach plan | Recommended | Open |
| **Mar 7 (Fri)** | **Internal target:** '887 non-provisional filed with § 1.78(b) petition; all four Annexes executed | Recommended | Open |
| Mar 8 (Sat) | Outer restoration limit for '887 (14 months from Jan 8, 2024) | § 1.78(b); 35 U.S.C. § 21(b) roll-forward to Mon Mar 10 likely, but do not rely | Open |
| **Mar 10 (Mon)** | **Term Sheet § 6.2(g) deadline: IP agreements 15 business days before March 31 closing** (computed) | Term Sheet §§ 6.2(g), 6.4 | Open |
| Mar 15 (Sat) | Date stated in Term Sheet § 6.4 and Ridgeline letter for delivery | Falls on a Saturday; treat as Mar 14 unless Ridgeline confirms in writing | Open |
| Mar 16 (Sun) | No-shop (§ 9.4) expires; binding provision | Term Sheet § 9.4 (60 days from Jan 15) | Confirm extension with Cascade if closing slips |
| Mar 28, 2025 (Fri) | 24-month Helix non-solicitation covenants lapse absent tolling | Helix Agreement §§ 6.1–6.2, 9.2 (likely void under Bus. & Prof. Code § 16600 anyway) | Note only |
| Mar 31 (Mon) | Target closing | Term Sheet § 6.4 | Open |
| Apr 30 (Wed) | Either party may terminate if conditions unsatisfied | Term Sheet § 6.4 | Open |
| Closing + 3 months | Record patent assignments to protect against later purchasers | 35 U.S.C. § 261 | After execution |

# 3. Chain of title, asset by asset

| Asset | Who holds record or legal title today | What the Company has in writing | Gap | Fix (in omnibus agreement or otherwise) | Rating |
|---|---|---|---|---|---|
| **SynthOS Prototype Algorithms** (pathway design; Sept 2022–Feb 2023; Narayanan) | Narayanan, subject to a possible Whitfield claim under its IP policy | Narayanan CIIAA (Apr 1, 2023). It covers only inventions "during the period of Employee's employment" (§ 4.2). Schedule A lists the algorithms as a Prior Invention, but Schedule A is an exclusion list and assigns nothing. The CIIAA has no license-back for Prior Inventions. Copy in file is unsigned | No assignment; no license. Pre-incorporation IP is not covered | Annex A § A-1, § 2.3 (present assignment); Whitfield quitclaim (A-6) | **Critical** |
| **'214 Application** (sole inventor Narayanan) | Narayanan (no recorded assignment in file) | None recorded | Priority lost; title depends on Narayanan assignment and Whitfield resolution | Exhibit 1 assignment; record at USPTO; non-provisional filing; disclosure review | **Critical** |
| **'887 Application** (co-inventors Narayanan and Yeh) | Narayanan and Yeh, each as co-owner | Yeh CIIAA covers only inventions during employment (from Apr 15, 2023). What matters is conception, not filing. Yeh's contributions made after April 15, 2023 fall within the CIIAA; his earlier contributions do not. The architecture subject matter overlaps his Helix-period work | Priority restorable only until Mar 8/10; co-owner title is complicated by Helix claim | Exhibit 1; § 1.78(b) petition; Helix quitclaim | **Critical** (time) / **High** (title) |
| **Software architecture and codebase** — Yeh's contributions from ~Nov 2022 through Apr 14, 2023 | **Helix Dynamics likely** (see § 4.2 below); otherwise Yeh | Nothing. Yeh's Schedule A is blank. Yeh CIIAA is a during-employment assignment only | Pre-CIIAA and Helix-period gap | Annex B; Helix quitclaim; code-provenance review | **High** |
| **Post-Apr 15, 2023 codebase** (Yeh) | Company | Yeh CIIAA §§ 3.2–3.3 (present assignment and WMFH) | Limited; confirm no Helix-era code carried forward | Provenance review | Low |
| **VossFold — original code** (MIT, May 2022) | Voss (copyright). Possible UC Berkeley claim if developed with University resources | Voss CIIAA covers only Company Inventions created during employment. Schedule A is blank and unsigned. The MIT license is irrevocable as to the public | Company does not own the original code. Public license cannot be withdrawn | Annex C § C-2 acknowledgment; assignment of Voss's rights subject to MIT; UC confirmation (C-3) | **High** |
| **VossFold — improvements** (Jun 2023 onward; Voss) | Company | Voss CIIAA § 3.2 (present assignment); § 3.3 (WMFH) | Low, subject to open-source and UC questions | Annex C § C-1(a) | Low–Medium |
| **UI/UX designs, wireframes, prototypes, style guides** (Kapoor) | Kapoor (copyright). Company has at best an implied non-exclusive license | Kapoor Agreement § 4.2 ("shall be considered work made for hire") with no present assignment and no backup assignment | Work-for-hire designation likely ineffective; no written transfer under 17 U.S.C. § 204(a) | Annex D (present assignment; WMFH superseded; additional consideration) | **High** |
| **Other 4 employees and 2 consultants** (8 employees and 3 consultants per Term Sheet § 9.1 and diligence letter) | Unknown | Only three employee CIIAAs and one contractor agreement in our file | Unknown | Obtain all; form a standard CIIAA and contractor assignment; cover before closing | **High** (until verified) |
| **Trade secrets** (algorithms, training data, data models) | Company, if reasonable measures and ownership are established | Confidentiality covenants exist in CIIAAs but lack DTSA immunity notice (18 U.S.C. § 1833(b)(3)). Kapoor's confidentiality expires three years after disclosure | Possible taint from Whitfield portal data and Helix materials; weakened DTSA remedies | Annexes; § 6.3 DTSA notice; provenance review | **Medium** |
| **Open-source components** (14 libraries) | Third-party licensors | Inventory prepared by Yeh (Feb 8–10, 2025). No formal audit | Three GPL v3 static links (see § 6) | Audit; re-architecture or replacement; disclosure | **High** |
| **Trademarks** ("Nextera Biosciences," "SynthOS") | Company (common-law only) | No federal filings | No registrations; clearance unknown | Clearance search; intent-to-use applications | Medium |
| **Domain** nexterabio.com | Unknown registrant | Not in file | Registrant might be an individual | Confirm registrant is the Company | Low |

# 4. Founder and contractor analysis

## 4.1 Dr. Priya Narayanan

**Pre-incorporation algorithms.** Narayanan developed the Prototype Algorithms from September 2022 to February 2023 while she was a postdoctoral researcher at the Whitfield Institute for Bioengineering (June 2019–February 2023). Her Schedule A describes the work as "developed during postdoctoral fellowship. Personal project developed on personal time using personal equipment." That language helps the personal-time argument on one point, but it also concedes the work was done during the fellowship.

**Whitfield claim.** The Whitfield policy (WI-IP-2018-003, § III.A) says inventions conceived or first reduced to practice using "Institute Resources" "are the property of the Institute," and that personnel "by acceptance of appointment hereby do assign" those rights. "Hereby do assign" is present-assignment language. Under *FilmTec Corp. v. Allied-Signal Inc.*, 939 F.2d 1568 (Fed. Cir. 1991), and *Bd. of Trs. of Leland Stanford Junior Univ. v. Roche Molecular Sys., Inc.*, 583 F.3d 832 (Fed. Cir. 2009), aff'd, 563 U.S. 776 (2011), a present assignment of future inventions transfers legal title when the invention is made. If Whitfield's rights attach, a later assignment by Narayanan to Nextera passes no legal title.

The personal-time carve-out (§ III.B) requires both that the invention was made entirely on personal time and that it was made without "Institute Resources." "Institute Resources" is defined (§ II.D) to include "computing systems," "proprietary databases," and "research materials." Narayanan says she used personal equipment, but she also says she "occasionally accessed" Whitfield's genomic databases to obtain reference sequences and enzyme annotations. Whether that access used an Institute system or account is a fact we need. Her own account therefore does not clearly satisfy both prongs. She also did not make the disclosure required by § IV, which applies "regardless of whether [the personnel member] believe[s] the Invention was made using Institute resources." The § VI pre-departure consultation is encouraged rather than mandatory, but the file does not show she used it. She has not requested an OTL determination (§ III.B, 60-day turnaround).

Practical view: the claim is **High** in likelihood of being asserted once Whitfield learns of the company, and **High to Critical** in impact because it goes to legal title. Narayanan is charged with notice as CEO. The Company likely cannot claim bona fide purchaser status under 35 U.S.C. § 261, which protects only against prior unrecorded interests, so the Company should not assume that status.

**Nextera CIIAA.** The copy in our file has blank signature lines on both the body and Schedule A, although its footer says "Executed April 1, 2023." We must get the executed original. Even if the CIIAA is signed, Schedule A only excludes items; it does not assign them. Nothing in the CIIAA grants the Company a license to pre-employment Prior Inventions (compare the Yeh CIIAA § 3.1, which does). That leaves the Company with, at most, an implied license, and the omnibus agreement corrects this (§ 2.3; Annex A).

**Inventorship.** Narayanan is sole inventor on the '214 Application. Given Yeh's architecture contributions, we should check whether any '214 claim depends on Yeh's work. The '887 Application lists both.

## 4.2 Marcus Yeh

**Yeh CIIAA.** Yeh signed a CIIAA dated April 15, 2023, effective after incorporation (March 14, 2023). It covers only Inventions "during the term of Employee's employment" and assigns nothing that came before. Schedule A is blank and unsigned. Under § 3.1, a blank Schedule A is a representation that there are no Prior Inventions. That representation is inaccurate if Yeh's pre-employment contributions are his. Note the CIIAA carries our firm's form footer ("Birchwood & Sato LLP — Form CIIAA v.3.1"). See § 8.3 below.

**Helix Dynamics.** Yeh was employed by Helix as a Senior Software Engineer from July 10, 2018 until about March 28, 2023. Helix's agreement is a strong instrument for Helix:

- § 4.2: Yeh "hereby irrevocably assigns" all Inventions conceived "during the term of Employee's employment ... whether or not during working hours or using Company equipment." This is a present assignment and reaches off-hours work.
- § 4.5: work within the scope of employment is a work made for hire.
- § 1.2: Yeh's duties include "system architecture design" and software development, and he must devote full working time and avoid conflicting outside business activity.
- Exhibit B: Yeh listed no prior inventions.

Cal. Labor Code § 2870 protects an employee's off-hours invention only if it does not relate "at the time of conception or reduction to practice ... to the employer's business." Helix's business, as described in its agreement, is "developing and commercializing software solutions for the biotechnology industry." The SynthOS architecture (distributed computing, data pipelines, APIs) is closely related to that business. We should therefore assume Helix has a strong claim to the Nov 2022–March 2023 architecture contributions, subject to facts we do not yet have (the commit history, the equipment used, and the features built).

Helix's post-employment covenants are likely void under California law (Bus. & Prof. Code §§ 16600, 16600.5). The 24-month customer and employee non-solicitation covenants run to about March 28, 2025. But the real exposure is ownership of code and possible use of Helix confidential information, not the restrictive covenants.

**Remedy.** A Helix quitclaim and release is the cleanest fix (Annex B § B-2(d)). A code-provenance review will tell us how much Helix-period code survives in the current codebase. If Helix-period code is significant, the fallback is clean-room re-implementation (Annex B § B-5).

## 4.3 Dr. Elena Voss

VossFold's original code was published under the MIT License in May 2022, before Voss joined Nextera on June 1, 2023. The MIT license lets anyone use, copy, modify, and distribute the code, provided the copyright and permission notice are included. It cannot be revoked. Three consequences follow:

1. The Company cannot claim exclusive ownership of the original code as published, and cannot stop others from using it. The Company's exclusive rights are in the improvements Voss made during employment (assigned by Voss CIIAA § 3.2) and in the integrated Company Technology, to the extent lawful.
2. Term Sheet Schedule 1 describes VossFold as "proprietary." That is inaccurate as to the base code and should be corrected before the Schedule is relied on.
3. Under 35 U.S.C. § 102(a)(1), the May 2022 publication is prior art to any patent on the base algorithm. The one-year inventor grace period (§ 102(b)(1)(A)) expired in May 2023. Any patent claim on the base algorithm is effectively barred. Improvements may be patentable, but any public disclosure of them must be reviewed first.

**University of California.** Voss completed her Ph.D. at UC Berkeley in 2022, and the original code was developed during her graduate studies. If UC resources, funding, or an appointment were involved, UC's intellectual property policies may give the Regents rights in the code. That is not established in the file. Annex C § C-3 requires Voss to confirm, and we should obtain her graduate-school documentation.

**Schedule A.** Voss's Schedule A is blank and her signature on it is unsigned. Her representation (§ 5.3) that she fully disclosed prior inventions is therefore inaccurate as to VossFold. Annex C § C-4 corrects this.

## 4.4 Rajiv Kapoor

Kapoor's Independent Contractor Agreement (July 15, 2023) uses a work-made-for-hire clause (§ 4.2) and no present assignment. Under 17 U.S.C. § 101, a work by an independent contractor is a work made for hire only if it falls within one of nine enumerated categories and the parties sign a written agreement. Software and user-interface designs generally do not fall within those categories. See *Community for Creative Non-Violence v. Reid*, 490 U.S. 730 (1989) (the statutory test governs; independent-contractor status is determined under agency principles). We should assume Kapoor owns the copyright in the design assets. The Company's position is an implied non-exclusive license under *Effects Associates, Inc. v. Cohen*, 908 F.2d 555 (9th Cir. 1990), which does not support exclusivity, licensing to third parties, or standing to sue infringers. Under 17 U.S.C. § 204(a), a transfer of copyright requires a signed writing of conveyance, which the agreement does not contain.

Two further points:

- **Work-for-hire framing and California law.** If Kapoor were a California resident, a work-for-hire agreement could make the Company his employer for workers' compensation and unemployment-insurance purposes (Cal. Lab. Code § 3351.5(c); Unemp. Ins. Code § 686). He is in Austin, Texas, so the risk is low, but Annex D uses a present assignment and expressly supersedes the work-for-hire characterization to avoid the issue.
- **Engagement status.** The Narayanan memo reports payments of $7,500 per month for nine months (August 2023–April 2024). The open-source inventory (February 2025) lists Kapoor as an "active consultant." We need to know whether work continued after April 2024, and whether any design work predates July 15, 2023.

Kapoor is unrepresented. Under Cal. Rules of Prof. Conduct, rule 4.3, we must make clear that we represent only the Company and must not give him legal advice. Annex D § D-10 includes that notice.

# 5. Patent prosecution

## 5.1 Status

| Application | Filed | Inventors | Title per Term Sheet § 8.2 | Title per Narayanan memo | Non-provisional | Priority status |
|---|---|---|---|---|---|---|
| '214 | Oct 18, 2023 | Narayanan | Core Pathway Design Methodology | Systems and Methods for Computational Design of Multi-Step Enzymatic Conversion Pathways | Not filed | **Lost** (12-month and 14-month dates passed) |
| '887 | Jan 8, 2024 | Narayanan; Yeh | Integrated SynthOS Platform Architecture | Integrated Platform Architecture for Scalable Enzymatic Pathway Design and Simulation | Not filed | **Restorable until Mar 8/10, 2025**, if unintentional-delay statement is accurate |

The titles do not match across the documents. We should verify them against the filing receipts before anything goes to Cascade.

## 5.2 Analysis

**'214.** A non-provisional filed now will have an effective filing date in 2025. Priority to October 18, 2023 cannot be recovered. Under 35 U.S.C. § 102(b)(1)(A), only the inventors' own disclosures made within one year before the new effective filing date are excepted from prior art. Any public disclosure, publication, or public use of the methodology before roughly March 2024 is therefore potentially prior art. Under *Helsinn Healthcare S.A. v. Teva Pharmaceuticals USA, Inc.*, 139 S. Ct. 628 (2019), a confidential commercial sale or offer can also trigger the on-sale bar. We need an inventory of all disclosures (investor decks, customer or pilot discussions, conference talks, GitHub, the Whitfield context) between October 2023 and now. We should also decide with Thorngate whether to pursue the '214 application at all, or only to preserve rights to narrower claims.

**'887.** A non-provisional with a petition to restore the right of priority under 37 C.F.R. § 1.78(b) can be filed up to 14 months after the provisional, which is March 8, 2025. The petition requires a statement that the delay was unintentional. The facts in the Narayanan memo (focus on fundraising, no decision not to file) may support that statement, but the statement must be accurate. A deliberate decision not to file is not unintentional. We should confirm with Narayanan and Thorngate before the petition is signed. The restoration does not cure any intervening disclosure, and it does not cure title. Yeh and Narayanan must each sign an assignment (Exhibit 1), and the Helix quitclaim should be obtained before the petition is filed if possible.

**Foreign rights.** The Paris Convention 12-month deadline for both provisionals has passed. Several foreign offices allow a restoration window of about two months, which would have run around December 2024 for the '214 and March 2025 for the '887. Availability varies by country. We have no PCT filing in the file. Thorngate should confirm the status of any foreign rights, which are likely lost.

**Inventorship.** Inventorship on both applications should be reviewed before any non-provisional is filed. An incorrect inventorship can be corrected under 35 U.S.C. §§ 116 and 256, but correcting it later is costly and invites challenge.

**Recordation.** Assignments should be recorded at the USPTO within three months of execution (35 U.S.C. § 261).

# 6. Open-source exposure

## 6.1 Facts

Per the February 2025 inventory (prepared by Yeh; no outside audit):

- 14 libraries: 3 GPL v3 (BioSeqTools 2.4; EnzymeGraph 1.1; PathwaySolver 3.0), 7 MIT, 4 Apache 2.0.
- All three GPL v3 libraries are **statically linked** into the Pathway Design Engine and "into the compiled platform binary."
- PathwaySolver is "called directly by proprietary SynthOS algorithms authored by Dr. Narayanan."
- The inventory itself is internally inconsistent. BioSeqTools is described as having "no dynamic linking alternative available," while the summary sheet says the team is "investigating feasibility of refactoring to dynamic linking or replacing with permissively licensed alternatives."
- The Narayanan memo describes the links as "into certain modules." The inventory describes them as in the compiled binary. We need to reconcile these.

## 6.2 Analysis

GPL v3 is a copyleft license. A "covered work" that conveys object code must be accompanied by the Corresponding Source of the work, and the whole work must be licensed under GPL v3 (§§ 5(c), 6). Static linking into a single binary is generally treated as creating a combined work. The FSF's position is that dynamic linking may also create a combined work, so refactoring is not a reliable fix on its own.

The critical distinction is **distribution**. GPL v3 has no network-use clause, unlike AGPL § 13. A pure hosted SaaS deployment in which the Company never conveys the binary to anyone may not trigger source-disclosure obligations. But the Company's business model is described as a "proprietary licensing model" and "licensing SynthOS on a commercial basis." Any on-premises install, desktop or client build, pilot delivered to a customer, or source or binary given to a partner is likely a conveyance. We do not know the distribution history.

The consequences are:

- If the binary has been conveyed, the Company may be out of compliance now, and the GPL's termination provisions (§ 8) may apply until cured.
- Proprietary algorithms (including the Narayanan Prototype Algorithms) that are combined with the GPL libraries could be required to be released under GPL v3.
- The Term Sheet § 8.3 representation that no component "would require the Company to disclose ... proprietary source code" cannot be given without a disclosure schedule.

## 6.3 Remediation options (for discussion with the CTO and the engineering team)

1. Confirm the distribution history. Determine whether any binary, container image, SDK, or source has been delivered outside the Company.
2. Commission an outside open-source audit (scope to Ridgeline's Category 3 requests, including the copyleft analysis they requested). Two to three weeks is realistic.
3. Replace the three libraries with permissive alternatives, or with implementations written in-house. This is likely the only option that works before closing for a product that is being licensed.
4. Separate the components into an independent program communicating over a network or IPC boundary. This may reduce risk but is fact-dependent and not a complete answer.
5. Seek commercial licenses from the copyright holders, if they offer them.
6. Disclose the issue and give a covenant to remediate by a stated date, with a specific indemnity or escrow if Cascade requires it.

# 7. Term Sheet and diligence issues

| Item | Where | Issue | Recommended action |
|---|---|---|---|
| Share count arithmetic | Term Sheet § 1.7 | States "approximately 3,833,014 shares." $8,000,000 ÷ $2.0870 ≈ 3,833,253, and the exact price gives 3,833,333 | Correct in the SPA and cap table; have the CEO certify the cap table (Term Sheet § 1.8) |
| Plan reserve | Term Sheet §§ 2.6(c), 6.3(m) | § 2.6(c) requires Series A consent above 1,500,000; § 6.3(m) contemplates 2,000,000 | Sequence the plan amendment and the Series A consent in the closing set |
| Founder non-compete | Term Sheet § 7.3 | Requires a 12-month non-compete "to the extent enforceable." Under Cal. Bus. & Prof. Code § 16600.5(d), entering into a void non-compete with a California employee is itself unlawful | Do not include; propose confidentiality and invention terms (already in omnibus agreement) instead |
| IP ownership representation | Term Sheet §§ 5, 8.1 | Company must represent it "owns all right, title, and interest" in SynthOS | Cannot be given flat. Use a knowledge-qualified rep with a disclosure schedule |
| OSS compliance representation | Term Sheet § 8.3 | No copyleft obligations would be triggered | Cannot be given without a disclosure schedule and remediation plan |
| Third-party claims | Term Sheet § 8.4 | Company must disclose "any prior employment ... relationships" that could give rise to claims | Disclose Whitfield and Helix now |
| Schedule 1 | Term Sheet Sch. 1 | VossFold described as "proprietary"; copyrights "owned by Company"; trademarks described without clearance | Correct |
| Patent titles | Term Sheet § 8.2 vs. Narayanan memo | Titles differ | Verify against filing receipts |
| Diligence letter cross-reference | Ridgeline letter, Category 1 preamble | Cites Term Sheet § 6.2(d); the IP condition is § 6.2(g) | Correct in our response without adopting the error |
| Diligence letter statute | Ridgeline letter, Category 2 | Cites 35 U.S.C. § 111(b) for the 12-month deadline. The correct provision is § 119(e)(1), with restoration under 37 C.F.R. § 1.78 | Do not adopt the citation in our response |
| Diligence letter date | Ridgeline letter; Term Sheet § 6.4 | "15 business days prior" to March 31 is March 10, not March 15 | Confirm the March 10 date in writing |
| Exclusivity | Term Sheet § 9.4 | No-shop ends March 16, before the March 31 closing | Extend with Cascade if closing slips |
| CEO bring-down | Term Sheet § 6.1(c) | CEO must certify reps are "true and correct" at closing | Narayanan cannot sign without the disclosure in this memo (see § 8.2) |
| Legal opinion | Term Sheet § 6.1(b) | Requires a Birchwood opinion | Recommend no opinion on IP title, and limit any opinion to due authorization and execution |
| Employee and contractor coverage | Term Sheet § 9.1 | All employees and material contractors must have agreements. Eight employees and three consultants reported; three employee CIIAAs and one contractor agreement in file | Obtain the rest now |
| Board approval | Term Sheet § 2.6(g); DGCL § 144 | Founder transactions must be arm's-length and Board-approved | Approve through disinterested directors, with the Seed director's participation if needed |

# 8. Process, ethics, and disclosure

## 8.1 Representation

We represent the Company (Cal. Rules of Prof. Conduct, rule 1.13). The founders' personal interests diverge from the Company's in several places:

- Narayanan has personal exposure to the Whitfield claim and to a possible breach of Whitfield's disclosure obligations. The Company may want her indemnity or a special escrow. She may want to minimize the Whitfield issue.
- Yeh has personal exposure to Helix (breach of confidentiality and loyalty, and code ownership). The Company may want to recover from him.
- Voss has personal exposure to any UC claim and to her inaccurate Schedule A.

Each of them should have independent counsel before signing, and our engagement letter should say so. Kapoor is unrepresented and rule 4.3 applies. Before we send anything to these individuals, we should run conflicts on Whitfield, Helix, UC Berkeley, Thorngate, Cascade, and the three GPL licensors.

## 8.2 Disclosure to investors

The patent priority loss, the Whitfield and Helix issues, the Kapoor work-for-hire gap, and the GPL issue are all material to Cascade's investment decision. The Term Sheet reps (§§ 5, 8.1–8.4) and the CEO's bring-down certificate (§ 6.1(c)) cannot be given accurately without disclosure. A knowingly inaccurate representation in a private securities offering carries securities-law exposure (including Cal. Corp. Code § 25401 and Rule 10b-5), and the Company would be exposed to indemnity claims after closing. The narrower question is how to disclose, not whether. We recommend disclosing the patent issue to Ridgeline before the March 7 target, in a form that does not waive privilege and is reviewed with the Company.

Ridgeline's Category 2 asks us to "confirm whether non-provisional applications have been timely filed." We cannot answer "yes" to that. The answer is "no," and the facts must be stated.

The Narayanan memo is privileged and addressed to us. It should be logged and withheld. The facts in it are not privileged and must be disclosed through the schedules and the diligence responses.

## 8.3 Our firm's form

The Yeh CIIAA carries the footer "Birchwood & Sato LLP — Form CIIAA v.3.1." Its gaps (no present assignment of pre-employment inventions, no requirement that Schedule A be completed, a blank Schedule A that is treated as a no-prior-invention representation, and no DTSA notice) are the same gaps that cause the Yeh, Narayanan, and Voss problems here. Before we characterize those gaps to the client or the investor, you may want to decide whether the firm should conduct an internal risk review, and whether any notice obligation applies. I have not reviewed the firm's other uses of this form.

## 8.4 Consideration and tax

The founders' assignments of pre-incorporation IP should be documented as a contribution in exchange for their founder shares (3,200,000 and 2,400,000 Common Stock). We should confirm with the stock purchase agreements whether the founders' shares were purchased or issued in exchange for technology, and whether § 83(b) elections were filed. Tax counsel should review before we describe the assignment as paid for by shares, because the answer affects § 351 and § 83 treatment. Agreement § 2.11 is drafted to allow for either answer.

# 9. Other items

- **Restrictive covenants in existing CIIAAs.** Each CIIAA and Kapoor's agreement contains a 12-month employee non-solicitation covenant. California courts have generally treated employee non-solicits as void (*AMN Healthcare, Inc. v. Aya Healthcare Services, Inc.*, 28 Cal. App. 5th 923 (2018)). Section 16600.5 creates exposure for entering into or attempting to enforce void covenants. The omnibus agreement contains none. Employment counsel should decide whether to amend the existing covenants at closing.
- **Trade secrets.** The CIIAAs lack the DTSA immunity notice. Under 18 U.S.C. § 1833(b)(3)(C), an employer that fails to give the notice cannot recover exemplary damages or attorney fees against an employee under the DTSA. § 6.3 of the omnibus agreement cures this prospectively for the four signatories. Kapoor's three-year confidentiality sunset is fixed in Annex D.
- **Trademarks.** "Nextera" is a common name, so a clearance search should precede any filing. We recommend intent-to-use applications in the appropriate classes after clearance.
- **Domain.** Confirm the registrant of nexterabio.com is the Company.
- **Missing agreements.** Obtain the CIIAAs for the other four employees and the other two consultants, and any offer letters with IP terms.

# 10. Recommended work plan

| When | Action | Owner |
|---|---|---|
| Feb 12 | Call Thorngate. Confirm status of both provisionals and the filing receipts. Instruct preparation of a '887 non-provisional and a '214 non-provisional, with § 1.78(b) petition for '887 | Partner / Associate |
| Feb 12 | Written advice to Narayanan and Yeh that we represent the Company; recommend independent counsel; request documents in Annex A § A-5 and Annex B § B-6 | Partner |
| Feb 13 | Send Kapoor the Rule 4.3 notice and the draft Annex D | Associate |
| Feb 14 | Request the Whitfield appointment file, the executed Narayanan CIIAA, and the Helix full agreement and separation records | Associate |
| Feb 14 | Engage open-source audit vendor; obtain architecture diagram and build configuration | CTO (Yeh) with Associate |
| Feb 17 | Commission code-provenance review of the repositories from first commit | Outside technical reviewer |
| Feb 19 | Disclose patent status and the OSS and Whitfield/Helix issues to Ridgeline, in a form we have approved with the client | Partner |
| Feb 21 | Circulate the omnibus agreement to founders' independent counsel and to Kapoor | Associate |
| Feb 28 | Whitfield and Helix release requests (through Company counsel, coordinated with the founders' counsel) | Partner |
| Mar 3 | Recording-ready Exhibit 1 assignments; board consent (disinterested directors) | Associate |
| **Mar 7** | **Target: all four Annexes signed; '887 non-provisional filed with § 1.78(b) petition** | All |
| Mar 10 | Term Sheet § 6.2(g) date; latest date for '887 restoration under § 21(b), not to be relied on | — |
| Mar 14 | Latest practical delivery date for the Term Sheet § 6.4 deliverables if Ridgeline has not confirmed March 10 | — |
| Mar 31 | Target closing. If Helix, Whitfield, or OSS remediation is open, propose an escrow or special indemnity, or move closing | Partner / client |
| Apr 30 | Term Sheet § 6.4 outside date | — |

# 11. Decisions for you

1. **Patent filings.** Authorize Thorngate to file the '887 non-provisional with the § 1.78(b) petition by March 7, and decide whether to file the '214 non-provisional.
2. **Disclosure to Cascade.** Approve the form and timing of disclosure of the priority loss and the other items in this memo.
3. **Closing structure.** Choose between (a) a special indemnity and escrow from the Company, (b) a founder indemnity (not recommended; see Agreement § 9.2 note), or (c) moving the closing date.
4. **Legal opinion.** Confirm the firm will not give an opinion on IP title.
5. **Independent counsel.** Approve the advice letters to the founders and Kapoor.
6. **Firm form.** Decide whether the firm should review the CIIAA v.3.1 form (§ 8.3).
7. **Open-source remediation.** Decide whether the Company should replace the three GPL libraries before closing, or disclose and remediate after closing.

# 12. Open questions for the client

1. Has SynthOS (in whole or in part) been delivered to any customer, pilot partner, investor, or other third party, in source or object form? If so, when, and under what terms?
2. Did the Whitfield open data portal require institutional credentials, and did Narayanan access it using an Institute account or from an Institute network?
3. Did any of the Prototype Algorithms, data, or notes reside on any Whitfield system, shared drive, or cloud account?
4. Was any of the Prototype Algorithm work presented, published, shared, or offered commercially before October 18, 2023? Before March 2024?
5. What is Yeh's exact first commit date on the SynthOS repository? What equipment did he use? Did he use any Helix-owned code, documents, or accounts?
6. Did Yeh's Helix separation include a return-of-property certification, and did he sign it?
7. Did Voss use any UC Berkeley funding, facilities, or personnel for VossFold? Is there a UC policy acknowledgment?
8. Did Kapoor do any design work before July 15, 2023 or after April 2024? Is he still engaged?
9. Who are the other four employees and two consultants? Do they have agreements?
10. Who is the registrant of nexterabio.com?
11. Are the stock purchase agreements for the founders' shares in the file? Were 83(b) elections filed?
12. Has the Company received any written claim from Whitfield, Helix, UC, or any open-source licensor?

# 13. Limits of this memo

- This memo is based only on the documents in the file: the Term Sheet, the Ridgeline diligence letter, Narayanan's February 5, 2025 memo, the Narayanan, Yeh, and Voss CIIAAs, the Kapoor agreement, the Helix agreement, the Whitfield policy, and the February 2025 open-source inventory. We have not reviewed USPTO records, Thorngate files, the Whitfield appointment file, the full Helix file, the SynthOS repositories, or the build configuration.
- Statutory and case citations are from memory and must be cite-checked before any external use, particularly the USPTO restoration rules and deadline computations, the California statutes, and the GPL v3 provisions.
- Calculations of deadlines and share numbers are ours and should be verified.
- The omnibus agreement is a first draft for internal review. It is not ready for signature until the Annex facts are confirmed, the bracketed items are resolved, and the approvals in § 11 are obtained.

*Attachment: Draft Omnibus Intellectual Property Assignment Agreement (ip-assignment-agreement.docx).*
