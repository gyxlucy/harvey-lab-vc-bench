<<PAGEBREAK>>

# PART 8 — CONSUMER REPORTS, ADVERSE ACTION, FURNISHING, AND IDENTITY THEFT

## 8.1 Permissible Purpose

**8.1.1 Requirement.** The Company shall obtain a consumer report only for a permissible purpose under FCRA § 604 (15 U.S.C. § 1681b), principally an application for credit initiated by the consumer or an account review permitted by law, and shall record the purpose for each pull.

**8.1.2 Prescreened pulls.** Prescreened solicitations are governed by Section 5.4.4 and FCRA § 604(c) and § 615(d).

**8.1.3 Account review.** Any account review, pre-screen, or periodic review of existing borrowers requires a documented permissible purpose and the Company's approval under Part 5 if communications result.

## 8.2 Adverse Action Program

**8.2.1 Scope.** Adverse action includes (a) denial or termination of credit; (b) a counteroffer that the applicant does not accept; (c) a change in terms less favorable than applied for; and (d) any other action defined as adverse action under ECOA (Regulation B, 12 CFR 1002.2(c)) or the FCRA (15 U.S.C. § 1681a(k)).

**8.2.2 Timing.** The Company shall send adverse action notices within 30 days after receiving a completed application, and within the period required for incomplete applications, counteroffers, and changes to existing accounts. The system shall flag each application approaching the deadline at day 20.

**8.2.3 Content.** Each notice shall include, at a minimum: the action taken; the name and address of the creditor; the statement required by Regulation B, including the principal reasons for the action (or the disclosure of the right to request specific reasons within 60 days, where the Company elects that method); the name, address, and telephone number of the federal agency that administers compliance with ECOA for the Company (currently the Consumer Financial Protection Bureau, subject to counsel's confirmation); the ECOA anti-discrimination statement; and where a consumer report was used, the consumer reporting agency's identity and contact information, the statement that the agency did not make the decision, the consumer's right to a free copy of the report and to dispute its accuracy, and, where a credit score was used, the disclosures required by FCRA § 615(a) (including the numerical score, the score range, the key factors, the date, and the source).

**8.2.4 Specific reasons.** Reasons stated in adverse action notices must be specific, accurate, and describe the principal factors that actually drove the decision, in plain language. Generic reasons such as "insufficient credit history" are permitted only where they accurately describe the factor and are mapped to the model's actual drivers. Each reason code shall be mapped in a controlled mapping table to specific model features, and the mapping shall be validated under Section 11.8.

**8.2.5 Templates and configuration.** All notice templates and the reason-code configuration in the loan origination system are controlled documents under Section 11.5. A template or configuration may be changed only after NPR Approval and validation of a test population that covers each decision path, each state, and each reason code.

**8.2.6 Quality assurance.** The Company shall perform quality assurance on adverse action notices each quarter, using a statistically valid sample stratified by decision type, state, channel, and model version. The minimum sample is 200 notices per quarter. In addition, 100% of notices generated under a model version or template version in its first 30 days after deployment shall be reviewed. QA results, exceptions, root causes, and remediation are reported to the CCO and to the Audit Committee.

**8.2.7 Remediation.** Any notice found to be deficient in timing, content, or reason accuracy shall be (a) identified for root cause within 10 business days; (b) corrected prospectively within 30 days; and (c) remediated for affected consumers under Section 4.5, including a corrected notice where required by law.

**8.2.8 Systemic look-back.** Where QA identifies a systemic deficiency, the CCO shall determine the population affected and the look-back required, and shall report to the Audit Committee within two business days of confirming the deficiency.

**8.2.9 Record retention.** Adverse action notices, the data relied upon, and the reason-code determination are retained for at least 25 months under 12 CFR 1002.12, and in any case for five years under Part 19.

## 8.3 Risk-Based Pricing

**8.3.1 Requirement.** [COUNSEL TO CONFIRM] Because the Company's APRs vary by creditworthiness from 7.99% to 35.99%, the Company may be required, when it grants credit on material terms less favorable than those offered to others based in whole or in part on a consumer report, to provide a risk-based pricing notice under FCRA § 615(h) (15 U.S.C. § 1681m(h)) and Regulation V, or to use the credit-score disclosure alternative under the applicable rule. The GC and CCO shall select the mechanism by the date in Appendix C, implement it in the origination flow, and test it.

**8.3.2 Content and timing.** The notice shall be delivered at the time required by the applicable rule and shall include the content required by law. Its content shall be reviewed under Section 5.2 as a Marketing Material if it contains promotional language.

## 8.4 Furnishing to Consumer Reporting Agencies

**8.4.1 Accuracy and integrity.** The Company, as a furnisher, shall maintain written policies and procedures regarding the accuracy and integrity of information it furnishes, as required by FCRA § 623(e) and Regulation V (12 CFR Part 1022). The policies include the data fields, the reporting cycle, the handling of disputes, and the controls that prevent furnishing of inaccurate information.

**8.4.2 Continuity after sale or transfer.** Approximately 65% of originated loans are sold to institutional investors within 30 days. The Company shall ensure that, for each sold loan, the furnishing responsibility is allocated in writing, that servicing transfers are reflected accurately in furnished data, and that the Company does not furnish inaccurate account status after sale or transfer.

**8.4.3 Disputes.** Direct disputes and CRA-forwarded disputes shall be investigated within the time required by FCRA § 623(b), with results reported to the consumer reporting agency. Disputes raised in complaints are handled under Part 15 and the complaint timeline.

**8.4.4 Integrity testing.** The Compliance function shall test furnished data monthly by sampling accounts and comparing furnished fields with the loan system of record, and shall report exceptions and corrections.

## 8.5 Identity Theft Prevention (Red Flags)

**8.5.1 Program.** The Company shall maintain a written identity theft prevention program designed to detect, prevent, and mitigate identity theft in connection with covered accounts, as required by the FTC Red Flags Rule (16 CFR Part 681) and, as applicable, Regulation V Subpart J (12 CFR Part 1022). The program shall be approved by the Board (or a committee of it) and overseen by the Audit Committee.

**8.5.2 Red flags.** The program shall identify red flags relevant to the Company's accounts, including: alerts, notices, or other warnings from consumer reporting agencies; presentation of suspicious documents; suspicious personal identifying information; unusual account activity (including changes in bank account, address, email, or phone, shortly followed by a payment or disbursement change); and notices from victims, law enforcement, or others.

**8.5.3 Responses.** Each red flag has a documented response, including: additional verification; declining the application; not opening or closing the account; notifying the borrower; and escalation to the BSA/AML Officer.

**8.5.4 Identity theft reports.** The Company shall block the reporting of information resulting from an identity theft once a valid identity theft report is received, as required by FCRA § 605B, and shall respond to alerts and active-duty alerts under FCRA § 605A and § 605.

**8.5.5 Annual report.** The program owner reports to the Audit Committee at least annually on the effectiveness of the program, incidents, and recommended changes.

## 8.6 Disposal of Consumer Report Information

The Company shall dispose of consumer report information and information derived from it in accordance with the FTC Disposal Rule (16 CFR Part 682) and FCRA § 628 (15 U.S.C. § 1681w), using the methods in Part 12.7.
