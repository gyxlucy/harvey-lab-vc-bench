# PRIVILEGED AND CONFIDENTIAL — ATTORNEY WORK PRODUCT

**RIDGELINE LAW GROUP L.L.P.**
1200 Pacific Avenue, Suite 400, San Francisco, California 94109

**MEMORANDUM**

**TO:** Jonathan Hale, Managing Partner, Cascade Ventures Fund III, L.P.

**FROM:** Amanda Whitfield, Partner, Ridgeline Law Group L.L.P.

**DATE:** March 15, 2025

**RE:** Nextera Biosciences, Inc. — Series A Intellectual Property Risk Assessment and Closing Recommendations

**PRIVILEGE:** This memorandum is prepared by counsel to the Lead Investor in anticipation of litigation and for the purpose of providing legal advice. It is privileged and confidential under the attorney-client privilege and the work-product doctrine. Do not distribute outside the Lead Investor's deal team and its advisors.

---

## I. EXECUTIVE SUMMARY

Nextera Biosciences, Inc. (the "**Company**") proposes to close an $8,000,000 Series A Preferred Stock financing (the "**Financing**") on or about March 31, 2025, at a $24,000,000 pre-money valuation. The Company's principal asset is the SynthOS Platform, a computational platform for designing novel enzymatic pathways. The Company has no revenue, no registered patents, and no federal trademark registrations; its value rests almost entirely on the integrity of its intellectual property ("**IP**") chain of title.

We have completed our IP due diligence review of the materials produced by the Company and its counsel, Birchwood & Sato L.L.P., including the executed Confidential Information and Invention Assignment Agreements ("**CIIAAs**"), the Kapoor Independent Contractor Agreement, the Company's invention disclosure memorandum dated February 5, 2025, the open-source inventory dated February 10, 2025, and the third-party agreements produced to date. Our findings are as follows:

**The Company's IP chain of title is materially defective and is not, in its current state, in a condition to support the representations and warranties required by Section 5 of the Term Sheet.** We have identified **one (1) critical**, **three (3) high-severity**, **three (3) moderate-severity**, and **one (1) low-to-moderate** issue. Two of the issues — the missed non-provisional patent deadlines and the static linking of GPL v3 components — are, in our view, **closing-critical** and cannot be cured by the March 31, 2025 closing date. A third — the Whitfield Institute ownership exposure — is a live third-party claim risk that the Company has not disclosed to the Institute and has not resolved.

Our overall recommendation is that the Lead Investor **should not close on the current terms without (a) specific, negotiated IP representations and warranties with a dedicated IP indemnity and a special indemnity escrow or holdback, (b) a pre-closing remediation plan with defined deliverables and deadlines, and (c) a valuation adjustment or price protection to reflect the impaired patent position.** We do not recommend walking away from the deal; the underlying technology and team are credible. We do recommend that the Lead Investor price and paper the risk rather than accept the Company's current IP representations at face value.

The table below summarizes our findings. Each is discussed in detail in Part III.

| # | Issue | Severity | Curable Pre-Closing? | Primary Recommendation |
|---|---|---|---|---|
| 1 | Non-provisional patent applications not filed; both provisional priority deadlines missed | **Critical** | No | Price protection; special indemnity; re-file strategy |
| 2 | GPL v3 libraries statically linked into core Pathway Design Engine | **High** | No (mitigable) | Refactor/replace as closing condition or covenant; special indemnity |
| 3 | Whitfield Institute ownership exposure over pre-incorporation algorithms | **High** | Partially | Obtain release/waiver or OTL determination as closing condition |
| 4 | Helix Dynamics exposure over Yeh's pre-departure contributions | **High** | Partially | Obtain release/waiver; specific Yeh representation |
| 5 | Narayanan pre-incorporation IP not assigned by CIIAA (Schedule A listing) | **Moderate** | Yes | Omnibus assignment (delivered) |
| 6 | Yeh Schedule A left blank/unexecuted | **Moderate** | Yes | Omnibus assignment (delivered) |
| 7 | Kapoor work-for-hire clause insufficient for full IP transfer | **Moderate** | Yes | Omnibus assignment (delivered) |
| 8 | VossFold MIT-licensed baseline vs. proprietary improvements | **Low–Moderate** | Yes | Boundary audit; confirmatory assignment (delivered) |

---

## II. SCOPE AND METHODOLOGY

We reviewed the following materials:

1. Series A Preferred Stock Financing Term Sheet, dated January 15, 2025;
2. CIIAA between the Company and Dr. Priya Narayanan, dated April 1, 2023 (including Schedule A);
3. CIIAA between the Company and Marcus Yeh, dated April 15, 2023 (including Schedule A);
4. CIIAA between the Company and Dr. Elena Voss, dated June 1, 2023 (including Schedule A);
5. Independent Contractor Agreement between the Company and Rajiv Kapoor, dated July 15, 2023 (including Exhibit A);
6. Employment Agreement between Helix Dynamics, Inc. and Marcus Yeh, dated July 10, 2018 (including Exhibits A and B);
7. Whitfield Institute for Bioengineering Intellectual Property Policy, Policy No. WI-IP-2018-003;
8. Company invention disclosure memorandum to Birchwood & Sato L.L.P., dated February 5, 2025;
9. SynthOS open-source component inventory, dated February 10, 2025; and
10. Our IP due diligence request letter to Birchwood & Sato L.L.P., dated February 1, 2025.

We have not yet received: (a) the Company's complete capitalization table certified as of the date immediately prior to Closing; (b) the executed non-provisional patent applications (which we understand do not exist); (c) the engagement letter with Thorngate Patent Group L.L.P.; (d) the Company's 2023 Equity Incentive Plan and option grant agreements; (e) the Company's employee handbook and IP policies; and (f) the complete personnel roster with agreement status for the eight (8) employees and three (3) consultants. Our conclusions are subject to receipt and review of these items. We reserve the right to supplement this memorandum.

---

## III. DETAILED FINDINGS

### Finding 1 — Non-Provisional Patent Applications Not Filed; Both Provisional Priority Deadlines Missed (CRITICAL)

**Facts.** The Company's patent portfolio consists of two U.S. provisional applications:

- **U.S. Provisional Application No. 63/589,214**, filed **October 18, 2023**, "Systems and Methods for Computational Design of Multi-Step Enzymatic Conversion Pathways," sole inventor Dr. Priya Narayanan; and
- **U.S. Provisional Application No. 63/612,887**, filed **January 8, 2024**, "Integrated Platform Architecture for Scalable Enzymatic Pathway Design and Simulation," co-inventors Dr. Narayanan and Marcus Yeh.

The Company's February 5, 2025 memorandum states: "We have not yet filed the non-provisional applications for either of these provisionals, but Thorngate Patent Group is working on it." The Company's CEO further states she has "been meaning to follow up with Thorngate Patent Group L.L.P. on the non-provisional filings but has been heavily focused on fundraising."

**Analysis.** A U.S. provisional application confers a priority date for a later non-provisional application only if the non-provisional is filed within **twelve (12) months** of the provisional filing date. 35 U.S.C. § 111(b)(2); 35 U.S.C. § 119(e). The deadlines were:

- For No. 63/589,214: **October 18, 2024** — **missed by approximately five (5) months** as of the date of this memorandum.
- For No. 63/612,887: **January 8, 2025** — **missed by approximately two (2) months**.

Neither deadline can be extended. The provisional applications have now lapsed as priority documents. The consequences are severe:

1. **Loss of priority date.** Any non-provisional application filed now will be accorded the actual filing date, not the 2023/2024 provisional dates. Any third-party application or public disclosure between the provisional filing date and the new filing date may constitute prior art against the Company's claims.
2. **Loss of the "patent pending" status.** The Company has no pending non-provisional application and therefore no enforceable patent rights and no pending claims to assert.
3. **Public disclosure risk.** The Company's CEO states the Company has been fundraising and engaging with investors and third parties. To the extent the SynthOS methodology has been disclosed without a confidentiality obligation, the Company may have forfeited patentability in the United States (one-year statutory bar, 35 U.S.C. § 102(b)) and in absolute-novelty jurisdictions abroad.
4. **No foreign priority.** No Patent Cooperation Treaty ("**PCT**") application appears to have been filed. The twelve-month PTC deadline has also passed for both provisionals, so foreign priority is lost as well.

**The Company's representation in Section 8.2 of the Term Sheet that it "owns all right, title, and interest in and to the SynthOS platform and all related intellectual property" is, in our view, misleading to the extent it implies a protectable patent estate.** The Company owns, at most, two lapsed provisionals and unregistered trade secrets and copyrights.

**Recommendation.** This is a **closing-critical** issue that cannot be cured by March 31, 2025. We recommend:

- (a) Require the Company to deliver, as a closing condition, a written opinion from Thorngate Patent Group L.L.P. as to (i) the current status of each provisional, (ii) whether any non-provisional or PTC application was filed within the statutory window, (iii) whether any remedial filing (e.g., a new non-provisional with a claim to the provisional under 35 U.S.C. § 119(e) or a request for restoration of the right of priority under 37 C.F.R. § 1.452) remains available, and (iv) an assessment of prior-art risk;
- (b) Require the Company to file new non-provisional applications promptly after Closing as a post-closing covenant, with a defined deadline (e.g., thirty (30) days);
- (c) Negotiate a **specific IP representation and warranty** that addresses the patent status directly, rather than relying on the general "ownership and non-infringement" representation in Section 5 of the Term Sheet;
- (d) Negotiate a **special indemnity** for patent-status losses, backed by a **holdback or escrow** of a portion of the purchase price (we suggest 10–15% of the investment, i.e., $800,000–$1,200,000) for a defined period (e.g., 24 months); and
- (e) Consider a **valuation adjustment**. The $24,000,000 pre-money valuation was set on the assumption of a protectable patent estate. With the patent estate impaired, we believe a reduction of 10–20% is defensible.

### Finding 2 — GPL v3 Libraries Statically Linked into the Core Pathway Design Engine (HIGH)

**Facts.** The Company's open-source inventory identifies fourteen (14) open-source libraries. Three (3) are licensed under the **GNU General Public License, Version 3 (GPL v3)**:

- **BioSeqTools v2.4** — sequence alignment subroutines, statically linked into the Pathway Design Engine;
- **EnzymeGraph v1.1** — enzyme interaction graph modeling, statically linked; and
- **PathwaySolver v3.0** — combinatorial pathway solving and constraint satisfaction, statically linked into the core engine and "called directly by proprietary SynthOS algorithms authored by Dr. Narayanan."

The inventory states that all three are "core dependencies of the Pathway Design Engine" and are "currently statically linked into the compiled platform binary." The Company's CTO states that "no dynamic linking alternative was available for this library" and that the Company is "investigating feasibility of refactoring to dynamic linking or replacing with permissively licensed alternatives." The inventory further states: "No formal open-source compliance audit has been conducted to date."

**Analysis.** GPL v3 is a strong copyleft license. Section 5 of GPL v3 requires that any "work based on the Program" be licensed under GPL v3 to anyone who receives a copy. Under the prevailing interpretation (and the Free Software Foundation's own guidance), **static linking of a GPL-licensed library into a proprietary program creates a single combined work that is a derivative work of the library**, triggering the copyleft obligation for the entire combined program. The Company's own inventory concedes this: "Copyleft Obligation? Yes — derivative works must be licensed under GPL v3."

The practical consequence is that **the Company may be legally required to release the source code of the Pathway Design Engine — the core of the SynthOS Platform — under GPL v3.** That would destroy the Company's proprietary licensing model, which the Term Sheet identifies as "the basis for the Company's proprietary licensing model." It would also breach the Company's representation in Section 8.3 of the Term Sheet that "no open-source component has been incorporated in a manner that would require the Company to disclose, distribute, or license any proprietary source code under the terms of any 'copyleft' or similar license."

We note that the Company's representation in Section 8.3 is, on the Company's own inventory, **inaccurate**. This is a representation-and-warranty exposure independent of the underlying license risk.

**Mitigation options.** There are three paths, none of which is free:

1. **Refactor to dynamic linking.** If the GPL v3 libraries are dynamically linked (e.g., as shared libraries loaded at runtime) and the Company's code does not otherwise form a single combined work, the copyleft obligation may be confined to the library itself. This is the least disruptive path but requires engineering work and is not guaranteed to succeed, particularly for PathwaySolver, which the inventory states is "called directly by proprietary SynthOS algorithms."
2. **Replace with permissively licensed alternatives.** The Company states no comparable alternatives were available "at the time of integration." That may no longer be true; the Company should re-evaluate.
3. **Isolate the GPL components behind a process boundary** (e.g., a separate service invoked over an API), which may avoid derivative-work status under some interpretations.

**Recommendation.** This is a **closing-critical** issue. We recommend:

- (a) Require, as a **condition to Closing**, delivery of a written open-source compliance report from a qualified third-party (not the Company's own engineering team) that (i) confirms the integration method for each GPL v3 component, (ii) assesses derivative-work status, and (iii) recommends a remediation path;
- (b) Require the Company to adopt a **formal open-source compliance policy** and to appoint a compliance owner, as a post-closing covenant;
- (c) Require a **remediation plan with defined milestones** (e.g., refactor or replace the three GPL v3 components within six (6) months of Closing), with the Lead Investor's consent right over the plan;
- (d) Negotiate a **specific open-source representation and warranty** and a **special indemnity** for open-source claims; and
- (e) Consider whether the Company's current representation in Section 8.3 of the Term Sheet should be qualified or replaced, given that it is inaccurate on the Company's own inventory.

### Finding 3 — Whitfield Institute Ownership Exposure over the Pre-Incorporation Algorithms (HIGH)

**Facts.** Dr. Narayanan developed the SynthOS prototype algorithms between September 2022 and February 2023, prior to the Company's incorporation on March 14, 2023. At the time, she was a postdoctoral researcher at the **Whitfield Institute for Bioengineering** (the "**Institute**"), where she was employed from June 2019 through February 2023.

The Institute's IP Policy (No. WI-IP-2018-003) provides that "inventions conceived or first reduced to practice using Institute Resources, facilities, or funding are the property of the Institute," and that "Institute Personnel are required to assign, and by acceptance of appointment hereby do assign, all such rights to the Institute." The Policy defines "**Institute Resources**" broadly to include "the Institute's laboratories, equipment, **computing systems, proprietary databases**, research materials, and funding." The Policy contains a personal-time carve-out, but the **burden of demonstrating** that an invention falls within the carve-out "rests with the Personnel member claiming it," and the carve-out requires that the invention be made "entirely on personal time **without any use of Institute Resources**."

Dr. Narayanan states that she developed the algorithms on personal time using her personal laptop and did not use Institute laboratories, equipment, computing systems, proprietary databases, research materials, or funding. **However, she also states that she "did occasionally access the Whitfield Institute's publicly available genomic databases during her development work, primarily to obtain reference sequence data and enzyme annotation records."** She characterizes these as publicly available resources accessible "without credentials or access restrictions."

Dr. Narayanan has **not** obtained a release, waiver, or written acknowledgment from the Institute, and has **not** sought a formal determination from the Institute's Office of Technology Licensing ("**OTL**") as to the applicability of the carve-out. She acknowledges that the definition of "Institute Resources" "is quite broad and could potentially be interpreted to include databases maintained and hosted by the Institute, even if those databases are publicly accessible."

**Analysis.** This is a live third-party ownership exposure over the **foundational layer** of the SynthOS Platform — the Pathway Design Algorithms, which the Company's own memorandum identifies as "the earliest layer of the SynthOS technology" and which are the subject matter of Provisional No. 63/589,214. The risk is not theoretical:

1. **The Policy's assignment is automatic and self-executing.** By accepting her appointment, Dr. Narayanan "hereby do[es] assign" to the Institute all inventions conceived or first reduced to practice using Institute Resources. If the Institute's databases count as "Institute Resources," the assignment operated automatically, and the Company never acquired title.
2. **The carve-out is narrow and the burden is on Dr. Narayanan.** The carve-out requires **no use** of Institute Resources. Even occasional access to Institute-hosted databases may defeat it. The Policy does not carve out "publicly available" resources; it defines "Institute Resources" to include "computing systems" and "proprietary databases" without a public-access exception.
3. **The Policy's disclosure obligation was breached.** The Policy requires all Institute Personnel to "promptly disclose" any invention made during the appointment, "regardless of whether they believe the Invention was made using Institute Resources." Dr. Narayanan does not appear to have made any disclosure. The Policy states that failure to disclose "may constitute a violation of the terms of appointment and may result in disciplinary action." This failure may also weaken the Company's equitable position.
4. **The Policy's dispute-resolution mechanism is unfavorable.** Disputes go first to the Institute's IP Review Committee (composed of the Provost, General Counsel, and two faculty), then to binding arbitration in Cambridge, Massachusetts. The Company would be litigating in the Institute's home forum under the Institute's own policy.
5. **The Policy's commercialization restriction is a further trap.** The Policy prohibits "unauthorized use or commercialization of Institute-owned IP" and requires prior written approval from the OTL before any commercialization. If the Institute owns the algorithms, the Company's entire commercialization of SynthOS may be unauthorized.

**Recommendation.** This is a **high-severity** issue that is **partially curable** pre-closing. We recommend:

- (a) Require, as a **condition to Closing**, either (i) a written release, waiver, or acknowledgment from the Institute's OTL confirming that the SynthOS prototype algorithms are not Institute-owned, or (ii) a formal OTL determination under the Policy's carve-out procedure (the Policy provides for a written determination within sixty (60) days of a complete submission — note that this timeline may not fit the March 31 closing, so the Lead Investor may need to accept a post-closing covenant with a holdback);
- (b) If a release cannot be obtained pre-closing, require a **special indemnity** and a **holdback** sized to the risk (we suggest $1,000,000–$1,500,000, given that the algorithms are the foundational layer of the platform);
- (c) Require the Company to make the OTL submission **promptly** and to keep the Lead Investor informed; and
- (d) Require a **specific representation** from Dr. Narayanan and the Company as to the Institute relationship, the absence of any Institute funding or resource use, and the disclosure history.

### Finding 4 — Helix Dynamics Exposure over Yeh's Pre-Departure Contributions (HIGH)

**Facts.** Marcus Yeh was employed by **Helix Dynamics, Inc.** ("**Helix**") as a Senior Software Engineer from July 10, 2018 through **March 28, 2023**. His Helix employment agreement (the "**Helix Agreement**") contains:

- a broad invention assignment provision covering inventions "conceived, developed, created, reduced to practice, or made by Employee ... during the term of Employee's employment with the Company, **whether or not during working hours or using Company equipment, supplies, facilities, or Confidential Information**" (Section 4.2);
- a **twelve (12)-month non-competition** covenant (Section 5.1); and
- **twenty-four (24)-month non-solicitation** covenants (Sections 6.1 and 6.2).

Dr. Narayanan's memorandum states that Mr. Yeh "began contributing to the SynthOS code architecture on weekends starting in **November 2022**, while he was still employed at Helix Dynamics." Mr. Yeh departed Helix on March 28, 2023. Mr. Yeh's CIIAA with the Company was signed **April 15, 2023** — after his Helix departure.

**Analysis.** The Helix Agreement's assignment clause is unusually broad: it reaches inventions made "whether or not during working hours or using Company equipment." On its face, it could be read to capture Mr. Yeh's weekend contributions to SynthOS made between November 2022 and March 28, 2023, even though those contributions were made on his own time and (per his representation) without Helix resources. The Company has **not** obtained a release or waiver from Helix.

The exposure is compounded by three factors:

1. **The contributions are to the core architecture.** The Company's memorandum states that the "Software Architecture and Codebase" was "primarily authored by Marcus Yeh" and is the subject matter of Provisional No. 63/612,887. If Helix has a claim, it reaches a core component.
2. **The non-competition and non-solicitation covenants may have been breached.** Mr. Yeh began working on SynthOS in November 2022 while still at Helix. If SynthOS is a "Competing Business" under the Helix Agreement (which covers "biotechnology software, bioinformatics platforms, laboratory information management systems, or any other products or services that compete with or are substantially similar to the Company's business"), Mr. Yeh's work may have breached the non-competition covenant. The non-competition period ran for twelve (12) months from March 28, 2023 — i.e., through March 28, 2024 — and the non-solicitation period through March 28, 2025. **The non-solicitation period is still running as of the date of this memorandum.**
3. **The Helix Agreement's non-competition covenant is governed by California law** (Section 5.3), and California's non-competition law has changed materially. Under California Business and Professions Code § 16000 et seq. (as amended by S.B. 699, effective January 1, 2024), non-competition covenants are void regardless of where signed, with narrow exceptions. This likely renders the Helix non-competition covenant unenforceable against Mr. Yeh, which **reduces** the non-competition risk but does **not** affect the invention-assignment risk, which is a separate contractual obligation.

**Recommendation.** This is a **high-severity** issue that is **partially curable** pre-closing. We recommend:

- (a) Require, as a **condition to Closing**, a written release, waiver, or acknowledgment from Helix as to any contribution by Mr. Yeh to the SynthOS Platform prior to March 28, 2023 (or, alternatively, a written confirmation that Helix asserts no claim);
- (b) If a release cannot be obtained, require a **specific representation and warranty** from Mr. Yeh and the Company as to (i) the absence of Helix resource use, (ii) the absence of any Helix confidential information in the SynthOS codebase, and (iii) the absence of any Helix claim; and
- (c) Require a **code-provenance audit** of the SynthOS codebase to confirm that no Helix code, data, or trade secret was incorporated, and to document the authorship and timing of each module;
- (d) Negotiate a **special indemnity** for Helix claims; and
- (e) Consider whether the Lead Investor should require a **representation as to the absence of any Helix claim** as a closing condition, given that the non-solicitation period is still running.

### Finding 5 — Narayanan Pre-Incorporation IP Not Assigned by Her CIIAA (MODERATE)

**Facts.** Dr. Narayanan signed her CIIAA on April 1, 2023. Section 4.2 of the CIIAA assigns inventions "conceived, developed, or reduced to practice ... **during the period of Employee's employment with the Company**." Section 1.3 defines "Prior Inventions" as inventions conceived prior to the commencement of employment "that are listed on Schedule A." Dr. Narayanan listed the "SynthOS prototype algorithms — developed Sept 2022 to Feb 2023" on **Schedule A** as a prior invention.

**Analysis.** The CIIAA's assignment clause is **forward-looking only** — it reaches inventions made during employment. The pre-incorporation algorithms were made before employment and are expressly listed on Schedule A as prior inventions. **The CIIAA therefore does not assign the pre-incorporation algorithms to the Company.** The Schedule A listing operates as an **exclusion**, not an assignment. Dr. Narayanan herself flags this uncertainty in her memorandum. This is a genuine gap in the chain of title.

**Recommendation.** This is **curable** and has been addressed by the **Omnibus Intellectual Property Assignment and Confirmatory Agreement** we have prepared for execution at Closing. Section 2.2 of the Omnibus Agreement effects a present assignment of all Pre-Incorporation IP, and Section 2.3 specifically addresses Dr. Narayanan's algorithms and waives the Schedule A listing. We recommend that the Lead Investor make execution of the Omnibus Agreement by all four Assignors a **condition to Closing**.

### Finding 6 — Yeh Schedule A Left Blank and Unexecuted (MODERATE)

**Facts.** Mr. Yeh signed his CIIAA on April 15, 2023. The Schedule A (Prior Inventions) to his CIIAA is **blank and unexecuted** — the table is empty, the "Additional sheets attached" checkboxes are unmarked, and the Employee Signature and Date lines are blank. Dr. Narayanan's memorandum confirms: "Marcus has mentioned to me that he did not complete Schedule A (Prior Inventions) at the time he signed the CIIAA — I believe the schedule was left blank."

**Analysis.** A blank, unexecuted Schedule A is a documentation defect. Under the CIIAA's own terms (Section 3.1), "If no Prior Inventions are listed on Schedule A, Employee represents that there are no Prior Inventions." So the blank schedule operates as a representation of no prior inventions — which is helpful to the Company. But the **unexecuted** state weakens the evidentiary value: a third party (e.g., Helix) could argue that the schedule was never completed and therefore the representation was never made. More importantly, the blank schedule does not address Mr. Yeh's **pre-engagement contributions to SynthOS** (November 2022 – April 15, 2023), which are neither prior inventions (they relate to the Company's business) nor employment-period inventions (they predate employment). They fall into a gap.

**Recommendation.** This is **curable** and has been addressed by the Omnibus Agreement. Section 2.4 specifically assigns Mr. Yeh's pre-engagement contributions, and Section 3.2 addresses the blank Schedule A and delivers a completed schedule on Exhibit A. We recommend that the Lead Investor make execution of the Omnibus Agreement a **condition to Closing**.

### Finding 7 — Kapoor Work-for-Hire Clause Insufficient for Full IP Transfer (MODERATE)

**Facts.** Rajiv Kapoor is an independent contractor (UI/UX designer) engaged under an Independent Contractor Agreement dated July 15, 2023. He created "all visual design assets, interaction flows, wireframes, and front-end component specifications for the SynthOS platform." He was paid $7,500 per month for nine months (August 2023 – April 2024), totaling $67,500. Section 4.2 of the Kapoor Agreement provides that all Work Product "shall be considered 'work made for hire' as defined by the U.S. Copyright Act (17 U.S.C. § 101 et seq.), and all right, title, and interest in and to such Work Product ... shall be the sole and exclusive property of the Company."

**Analysis.** The "work made for hire" doctrine under 17 U.S.C. § 101 applies automatically only to works prepared by **employees** within the scope of employment. For **independent contractors**, a work is a "work made for hire" only if it falls within one of nine (9) statutorily enumerated categories **and** the parties expressly agree in a signed writing that the work is a work made for hire. The enumerated categories include "a contribution to a collective work," "a part of an audiovisual work," and "a translation," but **do not include general software or UI/UX design deliverables**. The Kapoor Agreement's Section 4.2 does not identify any enumerated category, and the deliverables (UI design, wireframes, style guides, front-end specifications) do not obviously fall within one.

The consequence is that **the work-for-hire clause may be ineffective to vest copyright in the Company**, and it does not reach patent, trade secret, or other non-copyright rights in any event. The Company's ownership of the design assets therefore rests on a defective foundation.

**Recommendation.** This is **curable** and has been addressed by the Omnibus Agreement. Section 2.6 effects a present assignment of all Work Product and expressly acknowledges the work-for-hire clause's limitations. We recommend that the Lead Investor make execution of the Omnibus Agreement by Mr. Kapoor a **condition to Closing**. We also note that Mr. Kapoor is based in **Texas** and that the Kapoor Agreement is governed by California law with a JAMS arbitration clause; the Lead Investor should confirm that the assignment is effective under both California and Texas law.

### Finding 8 — VossFold MIT-Licensed Baseline vs. Proprietary Improvements (LOW–MODERATE)

**Facts.** Dr. Elena Voss developed the VossFold enzyme-folding algorithm during her graduate studies at the University of California, Berkeley. In **May 2022**, prior to joining Nextera, she published the original VossFold code as open-source software under an **MIT License** on GitHub. The original repository remains publicly available under the MIT License. Since joining Nextera on June 1, 2023, Dr. Voss has made "substantial modifications and improvements" to VossFold, including performance optimizations, new predictive models for non-standard amino acid residues, and custom integration interfaces for the SynthOS pipeline. The improved version is incorporated into SynthOS as the enzyme-folding module.

Dr. Voss's CIIAA Schedule A is **blank** (no prior inventions listed). Dr. Narayanan states she does "not believe that VossFold was listed on Dr. Voss's Schedule A."

**Analysis.** The MIT License is permissive: it permits use, copy, modification, and distribution, subject only to attribution and the inclusion of the license text. It does **not** impose copyleft obligations. So the fact that the VossFold Baseline is MIT-licensed does **not** prevent the Company from owning and exploiting the VossFold Improvements. The Company's rights in the **Baseline** are subject to the MIT License (i.e., the Company cannot claim exclusive rights in the baseline code, and third parties may freely use it), but the Company can own the **Improvements** free and clear of the MIT License, **except to the extent the Improvements constitute derivative works of the Baseline**.

The residual risk is a **boundary problem**: if the Improvements are so intertwined with the Baseline that they cannot be separated, a third party could argue that the Improvements are derivative works and therefore subject to the MIT License. The MIT License is permissive, so this is a **commercial-exclusivity** risk, not a copyleft risk — the Company could still exploit the module, but could not prevent others from using the MIT-licensed portions.

A secondary issue: Dr. Voss's CIIAA Schedule A is blank, and the VossFold Baseline was developed pre-employment. If the Baseline is a "Prior Invention" that Dr. Voss intended to exclude, the Company's rights in it may be unclear. The Omnibus Agreement addresses this by having Dr. Voss assign the Baseline subject to the MIT License and confirm that she does not claim it as an excluded prior invention.

**Recommendation.** This is a **low-to-moderate** issue. We recommend:

- (a) A **boundary audit** of the VossFold module to document which code is Baseline (MIT) and which is Improvements (proprietary), and to confirm that the Improvements are separable;
- (b) Execution of the Omnibus Agreement by Dr. Voss (Section 2.5 and Exhibit A-3 address this); and
- (c) A **representation** from Dr. Voss that she has not incorporated any third-party code into the Improvements other than the Baseline and the disclosed open-source components.

---

## IV. AGGREGATE RISK ASSESSMENT

We assess the aggregate IP risk to the Lead Investor's investment as **HIGH**. The Company's IP estate is not, in its current state, in a condition to support the representations and warranties required by Section 5 of the Term Sheet, and two of the identified issues (Findings 1 and 2) are **closing-critical** and cannot be cured by March 31, 2025.

We note that the Company's own representations in the Term Sheet are, in at least two respects, **inaccurate on the Company's own produced materials**:

- Section 8.3 represents that "no open-source component has been incorporated in a manner that would require the Company to disclose, distribute, or license any proprietary source code under the terms of any 'copyleft' or similar license." The Company's own open-source inventory states that the three GPL v3 components are statically linked into the core engine and that "derivative works must be licensed under GPL v3." **This representation is inaccurate.**
- Section 5 represents that "all founders, employees, and material contractors have executed valid and enforceable agreements assigning to the Company all intellectual property rights ... including any intellectual property developed prior to the Company's incorporation." On our review, the pre-incorporation IP was **not** assigned by the existing CIIAAs (Findings 5 and 6), and the Kapoor work-for-hire clause is **defective** (Finding 7). **This representation is inaccurate as to the pre-incorporation IP.**

These inaccuracies are themselves a basis for a representation-and-warranty claim and should be addressed in the definitive Stock Purchase Agreement.

---

## V. RECOMMENDATIONS

We recommend the following actions, in priority order:

### A. Closing Conditions (must be satisfied or waived at Closing)

1. **Omnibus IP Assignment Agreement.** Require execution and delivery of the Omnibus Intellectual Property Assignment and Confirmatory Agreement by the Company and all four Assignors (Dr. Narayanan, Mr. Yeh, Dr. Voss, and Mr. Kapoor). This cures Findings 5, 6, 7, and 8.
2. **Patent status opinion.** Require a written opinion from Thorngate Patent Group L.L.P. as to the status of both provisionals, the availability of any remedial filing, and prior-art risk. (Finding 1.)
3. **Open-source compliance report.** Require a written open-source compliance report from a qualified third party as to the GPL v3 components. (Finding 2.)
4. **Third-party releases.** Require the Company to use commercially reasonable efforts to obtain releases, waivers, or written acknowledgments from the Whitfield Institute and Helix Dynamics. If not obtained pre-closing, require a post-closing covenant with a holdback. (Findings 3 and 4.)
5. **Code-provenance audit.** Require a code-provenance audit of the SynthOS codebase documenting the authorship and timing of each module and confirming the absence of third-party code. (Findings 2 and 4.)

### B. Definitive Agreement Provisions

6. **Specific IP representations and warranties.** Replace or supplement the general IP representation in Section 5 of the Term Sheet with specific representations addressing (a) the patent status, (b) the open-source integration, (c) the Whitfield and Helix relationships, and (d) the chain of title.
7. **Special IP indemnity.** Negotiate a special indemnity for IP losses (patent status, open-source, third-party ownership claims), not subject to the general indemnity cap.
8. **Holdback or escrow.** Negotiate a holdback or escrow of 10–15% of the investment ($800,000–$1,200,000) for a defined period (we suggest 24 months) to secure the special indemnity.
9. **Post-closing covenants.** Require the Company to (a) file new non-provisional patent applications within thirty (30) days of Closing, (b) adopt a formal open-source compliance policy, (c) refactor or replace the GPL v3 components within six (6) months, and (d) pursue the Whitfield and Helix releases.
10. **Investor consent rights.** Require the Lead Investor's prior written consent over any IP-related action (e.g., licensing, assignment, or abandonment of material IP) until the remediation is complete.

### C. Valuation and Deal Structure

11. **Valuation adjustment.** Consider a reduction of 10–20% in the pre-money valuation to reflect the impaired patent estate. The $24,000,000 pre-money valuation was set on the assumption of a protectable patent estate; that assumption is no longer valid.
12. **Alternative structure.** If the Company resists a valuation adjustment, consider (a) a tranched closing (a portion of the investment held back until the remediation milestones are met) or (b) a milestone-based escrow release.

---

## VI. CONCLUSION

The SynthOS Platform is a credible technology with a strong technical team, and we do not recommend walking away from the deal. However, the Company's IP chain of title is materially defective, and the Lead Investor should not close on the current terms without the protections described in Part V. The two closing-critical issues (the missed patent deadlines and the GPL v3 static linking) cannot be cured by March 31, 2025, and the Lead Investor should price and paper those risks rather than accept the Company's current IP representations at face value.

We are available to discuss these findings and to assist in negotiating the definitive agreements. Please do not hesitate to contact the undersigned.

Respectfully submitted,

**RIDGELINE LAW GROUP L.L.P.**

Amanda Whitfield
Partner
California Bar No. 267593
awhitfield@ridgelinelaw.com
(415) 882-7118

---

*This memorandum is privileged and confidential. It is prepared by counsel to the Lead Investor for the purpose of providing legal advice and in anticipation of litigation. Do not distribute outside the Lead Investor's deal team and its advisors.*
