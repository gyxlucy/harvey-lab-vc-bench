<<PAGEBREAK>>

# PART 12 — PRIVACY, INFORMATION SECURITY, AND INCIDENT RESPONSE

## 12.1 Privacy Notices and GLBA

**12.1.1 Requirement.** The Company shall comply with the Gramm-Leach-Bliley Act privacy provisions and Regulation P (12 CFR Part 1016), including initial, annual (where required, including any exception available under 15 U.S.C. § 6803(f) and the rule's conditions), and revised notices.

**12.1.2 Content.** Privacy notices shall accurately describe: the categories of nonpublic personal information ("NPI") collected (including identity, financial, employment, educational, credit-bureau, bank-transaction (through the Plaid integration), payroll, marketing, and device and technical data); the categories of third parties to whom NPI is disclosed (including service providers, loan purchasers, consumer reporting agencies, and collection agencies); the opt-out rights and mechanisms; and the Company's security practices. The notice shall be reviewed within 30 days after any change in data categories (including the introduction of any new data category, such as educational data), sharing practices, or vendors.

**12.1.3 Delivery.** Initial notices are delivered at or before the time a customer relationship is established (and, for declined applicants, no later than the time of the adverse action notice where a notice is required). Electronic delivery requires consent under E-SIGN (Section 6.3).

**12.1.4 Revision.** The privacy notice dated January 2022 is superseded by the notice approved under this Part. The revised notice shall be delivered as required by Regulation P before any change in practices takes effect.

**12.1.5 Opt-outs.** Opt-out requests received by any channel (telephone, online, mail) shall be honored within the time required by law and recorded in the system of record.

**12.1.6 Data sharing with purchasers.** Loan sales are permitted under the GLBA exceptions. Purchase agreements shall restrict purchaser use of NPI to the purpose of the transaction and servicing, and require security safeguards and notice of incidents.

## 12.2 State Privacy Laws

**12.2.1 Applicability analysis.** [COUNSEL TO CONFIRM] The GC shall maintain, and update at least semi-annually, a written analysis of each comprehensive state consumer privacy statute and each state data-security statute applicable to the Company in each state in which it operates. The analysis shall identify each statute's applicability thresholds, exemptions (including entity-level and data-level GLBA exemptions, which vary by statute), the consumer rights and processes that apply to non-exempt data, and the deadlines.

**12.2.2 Non-GLBA data.** Data outside the GLBA exemptions (including website analytics, advertising-technology data, data from prospects who did not apply, marketing lists, and certain device data) may be subject to state privacy statutes. The Company shall identify such data in its data inventory and apply the required rights processes.

**12.2.3 Consumer rights.** Where a state statute applies, the Company shall maintain processes to receive, verify, and respond to consumer requests (access, correction, deletion, opt-out of certain processing, and any other right the statute provides) within the statutory timeframes, and shall record each request.

**12.2.4 Sensitive data.** Where a state statute requires consent for processing sensitive data, the Company shall obtain it before processing or shall confirm that an exemption applies.

## 12.3 Written Information Security Program (GLBA Safeguards Rule)

**12.3.1 Program.** The Company shall maintain a written information security program meeting the Safeguards Rule (16 CFR Part 314), as amended, that includes administrative, technical, and physical safeguards appropriate to the Company's size, complexity, and the sensitivity of the information it holds.

**12.3.2 Qualified Individual.** The Board designates the CCO as the Qualified Individual responsible for the information security program, unless the Board designates a Chief Information Security Officer ("CISO") in that role. The Qualified Individual shall have the authority, resources, and independence to direct the program, and shall report in writing at least annually to the Board. The Company shall fill a CISO position, or designate a qualified information security lead with a documented reporting line to the Qualified Individual, before the IPO process begins.

**12.3.3 Risk assessment.** The Qualified Individual shall maintain a written risk assessment that identifies reasonably foreseeable risks to customer information, assesses the sufficiency of safeguards, and is updated at least annually and upon material change. The first complete assessment under this Part shall be completed by the date in Appendix C. It shall cover the loan origination and servicing platform, the borrower portal, the Plaid and payroll integrations, email and collaboration tools, the all-staff distribution lists, shared drives and spreadsheets, remote access, endpoints, and each Tier 1 vendor.

**12.3.4 Access controls.** Access to NPI is limited to personnel with a documented need. Access rights are reviewed quarterly for systems holding NPI and within five business days of any change in role or departure.

**12.3.5 Authentication.** Multi-factor authentication is required for all users of systems holding NPI, for remote access, and for administrative accounts.

**12.3.6 Encryption.** NPI is encrypted in transit using TLS 1.2 or higher and at rest using AES-256 or an equivalent approved standard. Encryption keys are managed under a documented key-management procedure with restricted access.

**12.3.7 Logging and monitoring.** Systems holding NPI log user access and material actions. Logs are retained for at least three years (with at least 12 months immediately accessible), and are reviewed for anomalies at least weekly, with alerts reviewed within one business day for high-severity events.

**12.3.8 Data loss prevention.** The Company shall deploy controls that detect and block the transmission of NPI (including Social Security numbers, bank account numbers, and bulk applicant lists) by email, file-sharing, and removable media to unapproved recipients, and that flag transmissions to any distribution list containing more than 10 recipients.

**12.3.9 Change management.** Changes to systems holding NPI are documented, tested where feasible, approved, and logged.

**12.3.10 Training.** Personnel with access to NPI complete information security and privacy training under Part 14 at hire (before access) and annually, and phishing simulations at least quarterly.

**12.3.11 Testing.** The Company shall conduct a penetration test at least annually and vulnerability scans at least quarterly, and shall remediate findings by severity within timeframes set by the Qualified Individual.

**12.3.12 Service providers.** Service providers that access NPI are subject to Part 10.

**12.3.13 Evaluation.** The program is evaluated at least annually and upon material change, and the Qualified Individual reports the evaluation to the Board.

## 12.4 Data Handling Rules

**12.4.1 Classification.** Company data is classified as Public, Internal, Confidential, or Restricted. NPI, Social Security numbers, bank account data, income and employment data, credit-bureau data, and any applicant list are Restricted.

**12.4.2 Transmission.** Restricted data may be transmitted only through approved encrypted channels (the secure file-transfer system or the approved portal). It may not be transmitted by unencrypted email, by personal email or messaging, or by any file-sharing service not approved by the Qualified Individual.

**12.4.3 Distribution lists.** Distribution lists with more than 10 members may not receive Restricted data. All-staff and department-wide lists (including lists such as "ops-reporting-all") may not receive Restricted data under any circumstances. The Qualified Individual shall confirm the membership of each distribution list quarterly and document the confirmation.

**12.4.4 Reports and spreadsheets.** Working files containing Restricted data (for example, reconciliation worksheets) shall be stored only in access-controlled repositories, shall be minimized to the fields necessary, and shall be deleted after use under the disposal schedule.

**12.4.5 Misdirected data.** Any employee who sends or receives Restricted data in error shall report it within one hour to the CCO and the IT security function, and shall follow the instructions for recall and deletion. Recall and deletion do not discharge the reporting obligation.

**12.4.6 Personal devices.** Restricted data may not be stored on personal devices, and access from personal devices is permitted only through approved managed-device controls.

## 12.5 Incident Response

**12.5.1 Definitions.**

- **Security Event:** any observed or suspected event that may affect the confidentiality, integrity, or availability of Company information or systems, including misdirection of Restricted data.
- **Data Incident:** any unauthorized acquisition, access, use, or disclosure of NPI or other personal information held by the Company or a service provider, whether internal or external. An internal misdirection of Restricted data is a Data Incident, even where the recipients are employees. The good-faith access exception applies only where the person had authorized access for a legitimate business purpose, did not further use or disclose the information, and the access was consistent with the person's role. The determination of whether the exception applies is made by the CCO and GC and documented.
- **Notification Event:** a Data Incident that requires notice under a law applicable to the Company, as determined under Section 12.6.

**12.5.2 Reporting.** Every employee, contractor, and vendor shall report any Security Event or Data Incident immediately, and in any case within one hour of discovery, to the IT security function and the CCO. Reports may be made by telephone, email, or the hotline. Failure to report is a disciplinary matter.

**12.5.3 Incident record.** Every Security Event that is a Data Incident, and every Data Incident regardless of severity, shall be recorded in the incident management system within 24 hours of report, with: the date and time of discovery; the reporting person; the systems and data involved; the data elements; the number of individuals (and their states of residence, where known); the recipients (internal or external, with verification); containment steps; and the decision-maker's classification. A "low-risk" or "closed" designation is a determination, not a reason to omit a record.

**12.5.4 Severity classification.**

| Severity | Criteria | Response |
|---|---|---|
| S1 — Critical | Confirmed or probable external access to NPI at scale (100 or more individuals) or to full SSNs or account data; ransomware; compromise of a Tier 1 vendor holding NPI | Incident Response Team (IRT) convened within 2 hours; CEO, GC, CCO, and Audit Committee Chair notified within 4 hours; Board notified within 24 hours |
| S2 — High | Any external access to NPI; internal disclosure of Restricted data to a group outside the need-to-know population; loss of a device holding NPI | IRT within 4 hours; GC and CCO within 4 hours; Audit Committee Chair within two business days |
| S3 — Moderate | Internal misdirection of Restricted data limited to a need-to-know group or an internal list of 10 or fewer; limited access without evidence of misuse | IRT (CCO-led) within one business day; GC review within three business days; documented determination |
| S4 — Low | Security Event with no Restricted data involved and no evidence of compromise | Logged; reviewed within five business days |

**12.5.5 Incident Response Team.** The IRT consists of the CCO (incident coordinator, interim), the GC (legal lead), the Qualified Individual or CISO lead (technical lead), the VP Data Science or system owner (as relevant), Communications (external messaging), HR (where an employee is involved), and the CFO (for financial exposure and insurance). The CEO is executive sponsor for S1 and S2. The IRT engages forensic investigators and outside counsel as needed, through counsel, to preserve privilege where appropriate.

**12.5.6 Containment.** The IRT shall direct containment steps within the times in Section 12.5.4, including recall and deletion where data was misdirected (with written confirmation from each recipient, including the sender's sent-item evidence), revocation of access, system isolation, and preservation of evidence.

**12.5.7 Investigation.** The investigation determines the root cause, the complete set of data elements and individuals affected, whether the information was accessed or acquired, the recipients and their status, and whether similar incidents have occurred. It is documented in a written incident report.

**12.5.8 Legal determination.** For each Data Incident of severity S1, S2, or S3, the GC, with the CCO, shall issue a written legal determination within the timeframe stated in Section 12.5.4, stating: whether the incident is a Notification Event; the laws considered; the state-by-state analysis of residents affected; the basis for any conclusion that notice is not required; and the regulatory notice analysis (Section 12.6.4). The determination is retained under legal privilege as directed by counsel.

**12.5.9 Notifications.** Notices to individuals, regulators, consumer reporting agencies, the FTC, state attorneys general, and other parties are issued in the form, content, and timing required by Section 12.6, approved by the GC, and sent by the designated function.

**12.5.10 Law enforcement.** Where law enforcement requests delay of notice, the GC shall obtain the request in writing and document it.

**12.5.11 Post-incident review.** Within 30 days after closure of an S1, S2, or S3 incident, the IRT shall complete a post-incident review covering root cause, control failures, corrective actions, owners, and dates. Corrective actions are entered in the findings register.

**12.5.12 Board reporting.** S1 and S2 incidents, and any incident that results in a Notification Event, are reported to the Audit Committee at its next meeting and to the Board. The quarterly Board report includes the number and severity of incidents and the status of corrective actions.

**12.5.13 Testing.** The IRT conducts a tabletop exercise at least annually, including one scenario involving internal misdirection and one involving a vendor breach. Results are reported to the Audit Committee.

**12.5.14 Retention.** Incident records, legal determinations, notices, and evidence are retained for at least seven years after the incident is closed, or longer where required by law or legal hold.

## 12.6 Notification Obligations

**12.6.1 Framework.** The notification matrix in Appendix D identifies, for each state and the District of Columbia in which the Company operates: the applicable statute; the definition of personal information; the triggers (including encryption, risk-of-harm, and good-faith internal access exceptions); the timing for individual notice; the timing and threshold for attorney-general and regulatory notice; the content requirements; and the consumer-reporting-agency notice threshold. The matrix is maintained by the GC and reviewed at least annually and on every change in law. [COUNSEL TO CONFIRM every entry before adoption. The draft policy v0.3 covered Virginia only and contained statements requiring verification.]

**12.6.2 Timing.** Individual notice is provided without unreasonable delay and within the shortest deadline that applies to the affected individuals. The Company shall treat the shortest applicable deadline (Appendix D identifies jurisdictions that our understanding places on a 30-day outer deadline; each must be verified) as the operative deadline unless the GC determines otherwise in writing.

**12.6.3 Content.** Notices contain the content required by each applicable statute, and in any case include a description of the incident, the categories of information involved, the Company's contact information, the steps taken, and (where the statute requires or the Company elects to offer it) credit monitoring or identity protection services and the consumer's right to place a security freeze.

**12.6.4 Federal and regulatory notices.**

(a) **FTC.** Under the Safeguards Rule as amended, the Company shall notify the Federal Trade Commission of a "notification event" involving the information of 500 or more consumers as soon as possible, and no later than 30 days after discovery. [COUNSEL TO CONFIRM the rule citation and the 30-day deadline; the draft policy v0.3 stated 60 days.] A notification event means acquisition of unencrypted customer information without authorization, subject to the rule's definitions.

(b) **Other regulators.** The GC shall determine whether notice is required to the CFPB, state financial regulators (including licensing regulators), the Nevada Financial Institutions Division under the surviving obligations of the LoanVault consent order (Section 18.2), or other agencies, and shall document the determination.

(c) **Investors, lenders, and purchasers.** Where a loan purchaser, warehouse lender, or other counterparty has a contractual notice right, the GC shall identify it and give notice within the contractual period.

(d) **Insurance.** The CFO shall notify the cyber insurer within the policy's notice period, before any admission of liability.

**12.6.5 Vendors.** Vendors who experience an incident affecting Company data must notify the Company within 24 hours of discovery (Section 10.5.1(d)), and the Company shall have the vendor's cooperation in notifications.

**12.6.6 Disclosure in filings.** Any description of an incident in a public filing or investor communication is subject to Section 1.11.3.

## 12.7 Retention and Secure Disposal

**12.7.1 Schedule.** Records are disposed of under the schedule in Part 19 once the retention period and any legal hold have ended.

**12.7.2 Methods.** Paper records are cross-cut shredded or destroyed by a documented vendor under contract with a certificate of destruction. Electronic media are sanitized consistent with NIST SP 800-88 or destroyed. Removable media and devices are destroyed or wiped before reuse or disposal.

**12.7.3 Log.** Destruction is logged with the date, method, category of record, volume, and the person responsible. Destruction is suspended for any record subject to legal hold.

## 12.8 Consumer Requests Under Federal Law

Requests for access to information, correction, and dispute investigation under the FCRA (Section 8.4) and any request under GLBA or applicable state law are logged, verified, and answered within the required period.

## 12.9 Data-Sharing and Consent for Financial Data

The Company shall obtain consumer authorization for bank-transaction and payroll data before retrieval, shall limit use to the purposes disclosed to the consumer, shall not sell consumer financial data, and shall delete or de-identify data as required by its retention schedule and the data provider's terms. The Company shall monitor developments under the CFPB's personal financial data rights rule and make required changes within the compliance dates that apply to it.
