import re, glob, subprocess, os
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

files = sorted(glob.glob('[0-9][0-9]_*.md'))
files = [f for f in files if f != '00_front.md'] 
front = open('00_front.md').read()
contents = """
# Contents


**Part 1** Governance and Compliance Management System

**Part 2** BSA/AML, Customer Identification, and Sanctions

**Part 3** Fair Lending

**Part 4** Unfair, Deceptive, or Abusive Acts or Practices (UDAAP)

**Part 5** Advertising, Marketing, and Affiliate Oversight

**Part 6** Consumer Lending Operations: Disclosures, Payments, and State Eligibility

**Part 7** Military Lending Act and Servicemembers Civil Relief Act

**Part 8** Consumer Reports, Adverse Action, Furnishing, and Identity Theft

**Part 9** Debt Collection

**Part 10** Third-Party (Vendor) Risk Management

**Part 11** Model Risk Management and Change Governance

**Part 12** Privacy, Information Security, and Incident Response

**Part 13** Ethics, Whistleblower Protection, and Speak-Up Program

**Part 14** Compliance Training

**Part 15** Consumer Complaints Management

**Part 16** Regulatory Examinations, Investigations, and Corrective Action

**Part 17** Licensing and Regulatory Filings

**Part 18** Legacy Obligations and Acquisition Integration

**Part 19** Records and Retention


**Appendix A** Board and Audit Committee Compliance Dashboard

**Appendix B** Escalation Matrix and Thresholds

**Appendix C** [Privileged Annex] Gap-to-Policy Crosswalk and Remediation Schedule

**Appendix D** Data Breach Notification Matrix: Framework and Verification Register

**Appendix E** Checklists and Clause Requirements

**Appendix F** [Privileged Annex] Regulatory and Contractual Deadline Tracker

**Appendix G** [Privileged Annex] Record Discrepancies and Verification Items

**Appendix H** Definitions and Abbreviations

**Appendix I** Policy Acknowledgment

**Appendix J** Form of Board Resolutions
"""
# Insert contents before board transmittal
front = front.replace('<<PAGEBREAK>>\n\n# Board Transmittal Memorandum', '<<PAGEBREAK>>\n\n' + contents + '\n<<PAGEBREAK>>\n\n# Board Transmittal Memorandum', 1)

body = front + '\n\n' + '\n\n'.join(open(f).read() for f in files)

# proportional pipe-table separators
def fix_tables(text):
    lines = text.split('\n'); out=[]; i=0
    while i < len(lines):
        if lines[i].startswith('|') and i+1 < len(lines) and re.match(r'^\|[\s:\-|]+\|\s*$', lines[i+1]):
            # gather table
            j=i; tbl=[]
            while j < len(lines) and lines[j].startswith('|'):
                tbl.append(lines[j]); j+=1
            hdr=[c.strip() for c in tbl[0].strip().strip('|').split('|')]
            ncol=len(hdr)
            rows=[[c.strip() for c in r.strip().strip('|').split('|')] for k,r in enumerate(tbl) if k!=1]
            maxlen=[0]*ncol
            for r in rows:
                for c in range(min(ncol,len(r))):
                    L=len(r[c])
                    maxlen[c]=max(maxlen[c], min(L, 220))
            weights=[max(6, m) ** 0.85 for m in maxlen]
            tot=sum(weights)
            dashes=[max(3, int(round(60*w/tot))) for w in weights]
            sep='|'+'|'.join('-'*d for d in dashes)+'|'
            out.append(tbl[0]); out.append(sep); out.extend(tbl[2:])
            i=j; continue
        out.append(lines[i]); i+=1
    return '\n'.join(out)
body = fix_tables(body)
body = body.replace('<<PAGEBREAK>>', '\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n')
os.makedirs('build', exist_ok=True)
open('build/manual.md','w').write(body)
r = subprocess.run(['pandoc','build/manual.md','-f','markdown+pipe_tables+raw_attribute','-o','build/raw.docx','--standalone'], capture_output=True, text=True)
print('pandoc', r.returncode, r.stderr[:500])
