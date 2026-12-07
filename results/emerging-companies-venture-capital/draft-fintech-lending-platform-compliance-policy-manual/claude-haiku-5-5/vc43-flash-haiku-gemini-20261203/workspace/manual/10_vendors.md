<<PAGEBREAK>>

# PART 10 — THIRD-PARTY (VENDOR) RISK MANAGEMENT

## 10.1 Policy Statement and Scope

The Company may outsource functions but may not outsource its compliance obligations. The Company remains responsible for compliance by its service providers, and for any activity performed on its behalf. This Part applies to every third party that performs a function for the Company, or that receives, processes, stores, or transmits Company data or consumer information, or that interacts with consumers on the Company's behalf. This includes service providers, subcontractors (to the extent they are relevant to a service), collection agencies, marketing partners, data and identity providers, and external auditors and testing firms.

## 10.2 Inventory

**10.2.1 Requirement.** The CCO and CIO shall maintain a complete third-party inventory in the vendor management system. Each entry records: the legal entity; services; data categories accessed; systems accessed; locations; subcontractors; contract owner; contract date and renewal and notice dates; tier; SOC or other assurance reports and their dates; last diligence and monitoring dates; open issues; and exit plan.

**10.2.2 Completeness review.** The inventory is reconciled quarterly to accounts-payable records, system access logs, data-flow diagrams, and the marketing and partner register. Any third party identified outside the inventory shall be onboarded or terminated within 30 days.

**10.2.3 Known categories.** The inventory shall include at least the following categories, whether or not currently under contract: loan origination and servicing platform providers; application portal and borrower-facing services; credit reporting agencies; bank-account and income data providers (including bank transaction and payroll data providers); identity verification and fraud services; OFAC and sanctions screening; payment processors and ACH originators; collection agencies and law firms; print, mailing, and fulfillment vendors (including those that receive mailing lists); email, SMS, and telephony providers (including any call-center vendor for telephone payments); cloud and hosting providers; e-signature providers; whistleblower hotline; external auditor and SOC examiner; affiliates and lead generators; employer referral partners; and loan purchasers (which are not vendors but are subject to the data-sharing rules in Part 12).

## 10.3 Risk Tiering

**10.3.1 Tiers.** Each third party is assigned one of three tiers:

- **Tier 1 (critical):** a third party that (a) supports origination, underwriting, pricing, disclosure generation, servicing, collection, payment processing, OFAC or AML screening, or identity verification; or (b) holds NPI at scale; or (c) interacts with consumers in a way that could create UDAAP or licensing exposure; or (d) whose failure would materially disrupt operations.
- **Tier 2 (significant):** a third party that accesses NPI in limited volume, supports a regulated function on a non-core basis, or whose failure would cause material but recoverable disruption.
- **Tier 3 (low):** all others.

**10.3.2 Tier review.** Tiers are reviewed annually and upon any change in scope.

## 10.4 Due Diligence

**10.4.1 Initial diligence.** Before contracting, the business owner and the vendor-management function shall complete diligence proportionate to the tier, including: the vendor's compliance management and regulatory history (including enforcement, consent orders, complaints, and litigation involving consumer protection); information-security assessment (including the most recent SOC 2 Type II report, penetration test results, and remediation status); business continuity and disaster recovery; financial condition; insurance (cyber and errors-and-omissions); subcontractors and offshore locations; references; and specific diligence for the function (for example, model validation documentation for a model provider, or licensing and bonding for a collection agency).

**10.4.2 Tier 1 additional requirements.** Tier 1 vendors also require an on-site or virtual assessment at least annually, a test of incident notification, and documented review of the vendor's change-management controls for any system that affects consumers.

**10.4.3 Approval.** Tier 1 vendors require the written approval of the CCO and the GC. Tier 2 vendors require the approval of the CCO or delegate.

**10.4.4 No onboarding before diligence.** No vendor may receive Company data or perform a function before diligence and contract execution are complete, except as the CCO approves in writing for a defined period and with restricted data access.

## 10.5 Contract Requirements

**10.5.1 Mandatory clauses.** Every contract with a third party shall contain the clauses in Appendix E-3 applicable to its tier and function. At minimum, the contract shall include: (a) compliance with applicable law, including specific statutes applicable to the service; (b) audit and examination rights for the Company and its regulators; (c) information-security requirements and encryption standards; (d) incident notification within 24 hours after discovery of a security incident affecting Company data; (e) subcontractor approval and flow-down; (f) service levels and reporting; (g) insurance; (h) indemnification for data breach, regulatory fines and penalties (to the extent lawful), and third-party claims that is not subject to a general liability cap that would make the protection illusory; (i) confidentiality that survives for NPI for as long as the vendor holds it; (j) return or destruction of Company data within 30 days after termination, with certification; (k) record retention consistent with Part 19; (l) cooperation with regulators and with Company investigations; (m) change-of-control and assignment restrictions; (n) business continuity; (o) termination rights, including for regulatory direction, insolvency, and material breach; and (p) an exit and transition assistance obligation.

**10.5.2 Model providers.** Contracts with any provider of a model, decision engine, or AUS component shall require notice of any change to the model or configuration that affects decisions, pricing, disclosures, or adverse action reasons, at least 30 days before deployment (or such shorter time as the Company agrees), and shall permit the Company's validation under Part 11.

**10.5.3 Clause exceptions.** An exception to any mandatory clause requires written approval under Section 1.10.4 and is recorded in the vendor record.

## 10.6 Ongoing Monitoring

**10.6.1 Assurance reports.** For Tier 1 vendors, the Company shall obtain a SOC 2 Type II report (or equivalent) at least annually. The report period shall end within 12 months of the review. Where the report period ends more than three months before the review date, a bridge letter covering the gap is required. A report that does not cover the in-scope function (for example, a module used for adverse action notices) is insufficient, and a targeted assessment is required.

**10.6.2 Performance.** Service levels, complaint rates, error rates, and timeliness metrics are reviewed monthly for Tier 1 vendors and quarterly for Tier 2 vendors.

**10.6.3 Complaints and regulatory events.** Vendors shall report to the Company within two business days any complaint, regulatory inquiry, or litigation that relates to Company business. The vendor-management function reviews these reports and logs them in the complaint system where consumer-facing.

**10.6.4 Audit.** Tier 1 vendors shall be audited under the audit clause at least every two years, and in any event after a material incident, a material change in ownership or subcontractors, or a regulator's request. The Company shall exercise its audit rights where the SOC report does not cover a relevant control or where a complaint pattern suggests a problem.

**10.6.5 Risk rating.** Each vendor receives a risk rating (green, amber, or red) at least quarterly, based on diligence, performance, assurance, complaints, and open issues. Red ratings require a remediation plan within 10 business days and are reported to the Compliance Committee.

**10.6.6 Vendor validation.** Vendor-provided models, screening systems, and automated decisioning components are validated under Part 11 or Section 2.6.4 as applicable.

## 10.7 Issues, Escalation, and Termination

**10.7.1 Escalation.** Material vendor incidents, regulatory issues, or red ratings are escalated under Section 1.7.

**10.7.2 Remediation.** Vendor remediation plans specify actions, owners, dates, and evidence. Repeated failure results in a termination review.

**10.7.3 Termination.** Termination plans are prepared for every Tier 1 vendor before contract execution. The plan identifies replacement options, data-return steps, transition timeline, and continuity measures. Termination requires the approval of the GC and CCO.

**10.7.4 Concentration.** The CCO shall identify and report concentration risk where a single vendor supports more than one critical function, or where replacement would take longer than the Company's stated tolerance for disruption.

## 10.8 Specific Requirements for Designated Vendors

The following requirements apply to the Company's current principal vendors, as well as to any successor. Remediation dates are in Appendix C.

**10.8.1 Ridgeline Consulting Partners (loan origination, servicing, application portal).** (a) Obtain a current SOC 2 Type II report covering the period in Section 10.6.1 and a bridge letter; (b) obtain a targeted assessment of the adverse action notice generation module and reason-code configuration; (c) exercise the existing audit right for that module; (d) require model and configuration change notice under Section 10.5.2; (e) require that disclosure templates and calculations are subject to Section 6.1.3 test evidence; and (f) confirm that no independent model validation is performed by the vendor, and arrange validation under Part 11.

**10.8.2 Kestridge Mark Recovery Solutions, LLC (collections).** The requirements of Section 9.8.2 apply.

**10.8.3 Beacon Compliance Systems (OFAC screening and transaction monitoring).** Execute the validation under Section 2.6.4 immediately; confirm list-update frequency and latency in writing; obtain the vendor's assurance documentation; and confirm record-retention commitments.

**10.8.4 Clearpath Ethics Solutions (whistleblower hotline).** Execute a written service-level agreement under Section 13.6, including response times, data-handling commitments, retention, and reporting.

**10.8.5 Pinecrest Advisory Group (external auditor and SOC examiner).** The Audit Committee shall pre-approve each non-audit service engagement, including SOC examinations and compliance-related advisory work, in accordance with applicable auditor-independence rules. The Company shall confirm the auditor's independence before the IPO process begins.

**10.8.6 Plaid and payroll data providers.** Confirm the data-access agreements, consumer consent flows, permitted uses, retention, and deletion commitments. Assess readiness for the CFPB's personal financial data rights rule as and when it applies.

**10.8.7 Credit reporting agencies.** Confirm the agreements' permissible purpose certifications, furnishing requirements, and data-security requirements.

## 10.9 Affiliates and Marketing Partners

Affiliates, lead generators, and referral partners are subject to Part 5 in addition to this Part.

## 10.10 Records

Vendor files (diligence, contracts, assurance reports, monitoring, issues, and termination records) are retained for the life of the relationship plus five years under Part 19.
