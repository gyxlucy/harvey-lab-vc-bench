<<PAGEBREAK>>

# PART 11 — MODEL RISK MANAGEMENT AND CHANGE GOVERNANCE

## 11.1 Policy Statement and Scope

A "model" is any quantitative method, algorithm, machine-learning system, scorecard, rules engine, or threshold that produces an output used in a consumer-facing or regulated decision. Models in scope include: the Automated Underwriting System ("AUS") and its sub-models (including income-stability, employment-verification, bank-transaction categorization, and risk-tier models); pricing and APR-assignment logic; fee calculation; adverse action reason-code logic; prescreen and marketing-eligibility models; fraud and identity models; collections and right-party models; and any model used for AML or sanctions alerting. Spreadsheet calculations used in regulated decisions are in scope.

The Company's AUS determines creditworthiness for approximately 340,000 applicants a year and directly affects approval, pricing, and terms. It is treated as a Tier 1 model.

## 11.2 Model Inventory and Tiering

**11.2.1 Inventory.** The Data Science function and the CCO shall maintain a complete model inventory identifying each model, its owner, purpose, decision affected, data inputs, version history, validation status, tier, and last review date.

**11.2.2 Tiers.** Tier 1: models that determine approval, pricing, terms, disclosure content, or adverse action reasons, and any model that uses restricted factors. Tier 2: models that inform decisions or support operational consumer-facing functions. Tier 3: other models.

## 11.3 Development and Documentation Standards

**11.3.1 Design documentation.** Each Tier 1 and Tier 2 model shall have documentation covering: purpose; intended use and limitations; data sources and provenance (including consent basis); feature list with definitions and business rationale; transformation logic; training, testing, and validation data periods; performance metrics; known limitations; and fair lending assessment.

**11.3.2 Feature justification.** Each feature shall have a written justification stating its predictive basis, its relationship (if any) to any prohibited basis or proxy, the restricted-factor review result under Section 3.3, and its explainability for adverse action purposes.

**11.3.3 Explainability.** Each Tier 1 model shall be capable of producing, for each adverse decision, the principal reasons in terms that map to the reason codes in Section 8.2.4. Where a model's architecture does not permit this, the Company shall use an interpretability method approved under Section 11.8, and shall not deploy a model whose adverse-action reasons cannot be validated.

**11.3.4 Data governance.** Data used in the model shall be documented, obtained with the consents required by law and by Part 12, and subject to the minimization principles in Part 12.

## 11.4 Feature Governance

**11.4.1 Approved features.** The Compliance function and the Data Science function maintain a register of approved features, with the approval date and the fair lending assessment.

**11.4.2 Restricted features.** Restricted features (Section 3.3.2) may not be introduced, reinstated, or materially modified without (a) a written fair lending analysis under Section 3.6 that tests the feature for disparate impact by proxy group, including a less-discriminatory-alternative analysis; (b) an assessment of explainability and adverse action implications; (c) written approval of the CCO; (d) Compliance Committee approval; and (e) notice to the Audit Committee.

**11.4.3 Prohibited features.** Features that are prohibited under Section 3.3.1 may not be used under any circumstances.

**11.4.4 Feature-introduction freeze.** Until the Board adopts this manual, no feature may be introduced into the AUS without the approvals in Section 11.4.2.

## 11.5 Change Management and Deployment Gate

**11.5.1 Scope.** Any change to a Tier 1 or Tier 2 model is a "Model Change," including: a change in features, weights, coefficients, cutoffs, risk-tier boundaries, pricing rules, reason-code mapping, or data sources; a change in model version or software library affecting outputs; a bug fix that changes any output; a change in the loan origination system configuration that affects a decision, pricing, disclosure, or notice; and a retraining or recalibration.

**11.5.2 Classification.** Each Model Change is classified as Material (any change to features, approval logic, pricing, or reason codes; any change with a projected impact on approval or pricing above the threshold in Appendix B), or Non-material (other changes, including corrections that do not change outputs). The CCO approves the classification; the Data Science function may not self-classify a change as Non-material.

**11.5.3 Gate.** No Model Change may be deployed to production unless it has: (a) a completed change request in the controlled system of record; (b) a written impact assessment (fair lending, UDAAP, disclosure, adverse action, MLA, and privacy impacts, as applicable); (c) for Material changes, CCO approval and GC review; (d) validation evidence under Section 11.6; (e) test evidence for the adverse action and disclosure paths; (f) a rollback plan; and (g) a deployment record showing the approver.

**11.5.4 Segregation.** The requester of a Model Change may not approve it. The approver may not be the developer of the change. A deployment may not be approved by a person who is also the only person capable of deploying it, where that can be avoided.

**11.5.5 Absence of approver.** Where the CCO or a delegate is unavailable, the change shall be deferred or the Audit Committee Chair shall designate an approver in writing, consistent with Section 1.4.5. A Model Change may not proceed on the basis that a compliance reviewer was not available.

**11.5.6 System enforcement.** The Company shall implement system enforcement of the gate in the Ridgeline loan origination system and in the Company's model-deployment process no later than the date in Appendix C. Until then, deployment access for Tier 1 changes is restricted to named personnel, and each deployment is reconciled weekly to the approved change record.

**11.5.7 Emergency changes.** Emergency changes necessary to prevent imminent consumer harm or system failure may be deployed with the CCO's verbal approval, followed by written approval and full documentation within one business day.

## 11.6 Validation

**11.6.1 Independent validation.** Each Tier 1 model shall be independently validated (by a team or firm independent of its development) before initial deployment, after any Material change, and at least annually. Ridgeline does not perform independent model validation for the Company's AUS, and the Company shall engage a validation provider by the date in Appendix C.

**11.6.2 Validation scope.** Validation covers conceptual soundness; data; implementation accuracy (including reproduction of model outputs); performance and stability; fairness and disparate impact; explainability and reason-code accuracy; disclosure and pricing outputs; and limitations and compensating controls.

**11.6.3 Findings.** Validation findings are logged, rated, and assigned remediation. A Tier 1 model with an open high-severity finding may not be materially changed until the finding is resolved or a documented exception is approved.

**11.6.4 Validator independence.** Validators report to the CCO (or the Audit Committee for the validation of the AUS) and do not report to the Data Science function.

## 11.7 Ongoing Monitoring

**11.7.1 Performance.** Tier 1 models are monitored monthly for stability, approval rates, pricing dispersion, override rates, population drift, and performance against outcomes (default and delinquency).

**11.7.2 Fair lending.** Monitoring includes the fair lending measures in Section 3.6.1.

**11.7.3 Thresholds.** Each monitored metric has thresholds approved by the CCO. A threshold breach triggers investigation within five business days and reporting to the Compliance Committee.

**11.7.4 Annual model review.** Each Tier 1 model is reviewed annually by the model owner and the CCO, covering performance, fairness, documentation, and the continued need for each feature.

## 11.8 Adverse Action Mapping and Explainability

**11.8.1 Mapping.** The mapping between model features, reason-code logic, and the reason statements in adverse action notices is a controlled document. Changes to it are Material changes under Section 11.5.2.

**11.8.2 Validation of reason codes.** At each Material change and quarterly, the Company shall test, on a representative sample, whether the reason codes generated for declined applications correspond to the features that most influenced the decision. The results are reported under Section 8.2.6.

**11.8.3 Explainability method.** The Company shall document the method used to derive reasons from the model (including any approximation) and its limitations.

## 11.9 Model Change Log

**11.9.1 System of record.** Every Model Change shall be recorded in the controlled model change system, not in a spreadsheet or document repository. The record includes: change identifier; date; description; classification; features and components affected; requester; developer; approver(s); compliance reviewer and determination; impact assessment reference; validation reference; deployment date and version; test evidence; and post-deployment review.

**11.9.2 Completeness.** The Compliance function reconciles the change log to deployment records monthly.

**11.9.3 Retention.** Model change records are retained for the life of the model plus five years.

## 11.10 Remediation of Model Changes Made Before This Manual

**11.10.1 Scope.** The model changes logged in FY2024 are subject to the following review by the CCO, with counsel, to be completed by the date in Appendix C:

(a) **AUM-2024-003 (March 14, 2024), introduction of educational-institution name and degree type as credit-scoring features.** This change was deployed with a "Compliance Review: N" entry and without fair lending impact assessment or disparate-impact analysis. The feature remains suspended under interim directive I-1. The review shall: (i) reproduce the model with and without the feature; (ii) run disparate-impact and proxy analysis on approval, pricing, and terms; (iii) assess the performance gain against the disparity found; (iv) evaluate less discriminatory alternatives; (v) assess adverse action reasons affected since deployment; (vi) determine whether any applicant decisions since deployment should be re-decided or repriced; and (vii) report to the Audit Committee with a recommendation. The Company shall not reinstate the feature without the approvals in Section 11.4.2.

(b) **AUM-2024-004 (May 22, 2024), APR-calculation correction for 36-month loans.** The review shall confirm the Regulation Z APR computation for the affected loans (approximately 1,200 originated March 14 to May 22, 2024), document the tolerance analysis under Regulation Z, and determine any borrower remediation. The record states that the variance was up to 0.02%; the review shall document the root cause and why the error arose in a regulated disclosure.

(c) **AUM-2024-005 (July 30, 2024), bank-transaction categorization update.** The review shall extend the disparate-impact analysis to include the proxy analysis required by Section 3.6.1 and validate the adverse action reasons for applicants whose decisions depended on gig-income categorization.

(d) **AUM-2024-001, -002, and -006.** The review shall confirm that the compliance review and fair lending assessments recorded for these changes meet Section 11.5.3 and Section 3.6, and shall address the approval of AUM-2024-006 (which was approved by the CCO and GC) and the stated expected reduction of approval rates by approximately 1.5% for loans above $35,000.

**11.10.2 Self-approval.** The change log records that AUM-2024-003 was requested and approved by the same person. The Audit Committee shall review whether any other change was approved in the same manner.

**11.10.3 Log ownership.** The change log owner and the approver of record shall be identified in the controlled system, and the contact details of the owner shall be verified.

## 11.11 Governance and Reporting

The CCO reports to the Compliance Committee monthly and the Audit Committee quarterly on: Model Changes (number, classification, and gate compliance); open validation findings; monitoring threshold breaches; fair lending results for Tier 1 models; reason-code QA results; and status of the remediation in Section 11.10.

## 11.12 Roles

| Role | Responsibility |
|---|---|
| Model Owner (VP Data Science) | Model documentation, performance, change requests |
| Developers | Development, testing, and impact information |
| CCO | Classification, gate approval for Material changes, fair lending sign-off, validation oversight |
| GC | Legal review of Material changes; interpretation of regulatory requirements |
| Validation (independent) | Independent validation and findings |
| Audit Committee | Oversight; approval of validation scope for AUS; receives remediation reports |
