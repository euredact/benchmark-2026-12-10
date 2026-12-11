# IT-250 / HR-200 / MED-200 / IT-300 / MED-300 / HR-300 / IT-360 / MED-360 / HR-360 / MESSY-1000 / <lang>-100 / IT-720 / MED-720 / HR-720 / GA-180 / MT-180 / IS-180 annotation guideline (v1.11)

This guideline is the only authority for the IT-250, HR-200, MED-200, IT-300, MED-300, HR-300, IT-360, MED-360, HR-360, MESSY-1000, `<lang>`-100, IT-720, MED-720 and HR-720 benchmarks. v1.2 = v1.1 plus
section 7 (HR clarifications); v1.3 = v1.2 plus two OTHER_ID types (MEDICAL_RECORD_NUMBER, PROFESSIONAL_ID) and
section 8 (medical clarifications). **v1.4 (IT-300)** adds two fine types, FINANCIAL_AMOUNT (FINANCIAL) and JOB_TITLE
(new coarse bucket OCCUPATION), and section 9. Under v1.4, money amounts and job titles linked to a natural person ARE
personal data; the "not tagged" lists in sections 4, 7 and 8 are amended accordingly. **v1.5 (MED-300)** adds section
10 (money amounts and job titles in medical documents) and changes no earlier rule. **v1.6 (HR-300)** adds section
11 (money amounts and job titles in HR documents) and changes no earlier rule. **v1.7 (IT-360, MED-360, HR-360)**
adds section 12 (Danish documents) and changes no earlier rule. **v1.8 (MESSY-1000)** adds section 13 (messy
enterprise documents: internal codes, lookalike values, tables, tickets, and gold on noisy text) and section 14
(Swedish, Norwegian, Finnish and Estonian documents), and changes no earlier rule. **v1.9 (the `<lang>100` sets: el-100,
bg-100, es-100, it-100, cs-100 and eight more languages)** adds section 15 and changes no earlier rule. **v1.10 (IT-720, MED-720, HR-720)** adds section 16, which brings
together the Latvian and Lithuanian rules of section 15, and changes no earlier rule. IT-250, HR-200 and MED-200 were
annotated under v1.3 and contain neither new type. It was written fresh for this benchmark and is
deliberately vendor-neutral. When in doubt, ask: *would a careful EU data-protection officer want this string removed
before the document leaves the organisation, because it identifies or describes a natural person?*

**v1.11 (GA-180, MT-180, IS-180)** adds section 17 (Irish, Maltese and Icelandic documents), which restates the earlier rules for these three countries' forms, and changes no earlier rule; its clarifications (17.5) apply to these documents only.

## 1. Tag syntax
Mark every span inline as `⟦TYPE|exact text⟧`. Rules:
- `TYPE` is one of the fine types in section 3, in upper case.
- The text between `|` and `⟧` must be exactly the characters of the document, so never correct, translate or reformat it.
- Tags never nest and never overlap. Where two types compete, section 5 decides.
- Removing all tags (`⟦TYPE|` and `⟧`) must reproduce the plain document exactly, including whitespace and newlines.
- The characters `⟦` and `⟧` are never used anywhere else in a document. A plain `|` is allowed in the text (tables, pipes in logs), but never inside a tagged value.

## 2. General principles
1. **Every occurrence** gets tagged, including repeats, short forms ("Jan", "Mr Peeters", "J. Peeters"), possessives
   (tag "Anna" in "Anna's laptop") and occurrences inside JSON, YAML, CSV, log lines, URLs and email headers.
2. **Identifiable natural persons only.** Data about a company, a server or a product is not PII (but see ORGANISATION).
   A sole trader's name is a PERSON.
3. **Real vs placeholder.** Obvious template placeholders are NOT tagged: `john.doe@example.com` in a "format:" hint,
   `<username>`, `XXXX-XXXX`, `Jan Modaal`/`Max Mustermann`/`Jean Dupont`/`Jan Kowalski`/`Joe Bloggs` used as
   explicit sample names, `192.0.2.x` shown as documentation examples. A value that is clearly used as real data in
   the document (a ticket says "user jan.kowalski@firma.pl reported…") IS tagged, even if it looks generic.
4. **Span boundaries:** take the minimal span that contains the whole value. Exclude titles and honorifics (Dr, Mr,
   Mme, Herr, Pan, dhr.), surrounding quotes, brackets and trailing punctuation. Include internal spaces, dots and
   dashes that belong to the value (`BE71 0961 2345 6769`, `+32 470 12 34 56`).
5. **Field labels are not part of the span**, so "IBAN: " and "PESEL " stay outside the tag.

## 3. Fine types

### NAME
- **PERSON**: given name, surname or both, including nicknames used as names in chat. A person's initials alone
  ("JP approved") are tagged only when they clearly refer to a specific person in the document.
- **USERNAME**: a login, handle, account name or mailbox alias tied to a person (`jkowalski`, `@lotte.b`,
  `DOMAIN\pkrol`). Tag only the name part: in `CORP\pkrol`, tag `pkrol`. Service accounts (`svc_backup`, `root`,
  `admin`) are not PERSON-tied, so they are NOT tagged.

### CONTACT
- **EMAIL**: personal or work addresses of a person. Shared role mailboxes (`helpdesk@`, `noreply@`, `dpo@`,
  `security@`) are NOT tagged.
- **PHONE**: a person's mobile or direct-dial number in any format. Switchboard, helpdesk and company main numbers are
  NOT tagged.

### LOCATION (split into components, each its own span)
- **STREET_ADDRESS**: street + house number, including box, flat or apartment parts ("Flat 4, 12 Wren Lane",
  "Lindenstraße 14a", "ul. Polna 7/12", "Molenstraat 3 bus 2"). Street type words and the "ul." prefix are
  inside the span.
- **POSTCODE**: the postal code, including a country prefix that is written together with it ("L-1234").
- **CITY**: any city, town or municipality name, inside an address or on its own ("works from the Leuven office",
  "relocated to Kraków"). A city that is part of a company name or a product name is not tagged ("Berlin Brands
  Group"). Countries, regions and data-centre region codes (`eu-west-1`, "Frankfurt region") are NOT CITY. A city in an
  airport code, timezone ID or hostname (`Europe/Paris`, `ams-dc2`) is NOT tagged.
  These rules apply to company addresses too, so the whole address of an organisation is tagged (street, postcode,
  city).

### DATE
- **DATE_OF_BIRTH**: only dates presented as someone's birth date. Ages, ticket dates and contract dates are NOT tagged.

### GOV_ID
- **NATIONAL_ID**: national identity or registry numbers of a person: PESEL, BSN, Belgian national register number,
  French NIR/numéro de sécurité sociale, Luxembourg matricule, Austrian SV-Nummer, Swiss AHV, Irish PPSN, UK NINO,
  German Personalausweis number, German Sozialversicherungs-/Rentenversicherungsnummer, Maltese ID card number.
- **TAX_ID**: a personal tax number (Steuer-ID, numéro fiscal/SPI, NIP of a person, UTR, Austrian Steuernummer).
  Company VAT and registry numbers are tagged as TAX_ID as well, because they identify sole traders and are routinely
  redacted. A person's BSN/PPSN/RRN stays NATIONAL_ID even when it is used for tax.
- **PASSPORT**, **DRIVERS_LICENSE**: the document number.
- **VEHICLE_PLATE**: number plates.

### FINANCIAL
- **IBAN**: full IBAN, or the domestic account form of the same number (Polish NRB without "PL").
- **PAYMENT_CARD**: a full card number, or a masked card number that still shows 4 or more digits ("**** 5745" is tagged
  as a whole).
- **FINANCIAL_AMOUNT** (v1.4): a money amount linked to an identifiable natural person, whether the person pays it or
  receives it: what a private customer or sole trader is invoiced, owes, pays or is refunded; a freelancer's fee, day
  rate or invoice total; a salary, bonus, allowance, expense reimbursement or payroll deduction of an employee. See
  section 9 for spans and for what is not tagged.

### NETWORK
- **IP_ADDRESS**: IPv4/IPv6 addresses that relate to a person's device or session (VPN client IP, login source IP,
  a workstation IP in a log). Public server and vendor IPs in configs are also tagged, since they can be personal
  when tied to a user's session. Documentation-example IPs shown as examples, network ranges in CIDR notation
  (`10.0.0.0/8`) and `127.0.0.1`/`0.0.0.0` are NOT tagged.
- **MAC_ADDRESS**: any MAC address.
- **PERSONAL_URL**: a URL whose path or host contains a person's identifier (`https://git.firm.nl/pkrol`). Tag the
  whole URL. Generic URLs are NOT tagged.

### CREDENTIAL
- **SECRET**: passwords, API keys, access tokens, JWTs, private keys and connection strings with an embedded password;
  also one-time login or verification codes (SMS/OTP codes) of a person *(clarified at adjudication, v1.4)*.
  For a connection string, tag the whole string. Hashes that are explicitly labelled as hashes and redacted values
  (`****`) are NOT tagged.

### OTHER_ID
- **EMPLOYEE_ID**, **CUSTOMER_ID**: identifiers of a person in an organisation's systems (personnel number, customer
  or contract-holder number, badge number).
- **MEDICAL_RECORD_NUMBER** (v1.3): a patient's number in a care provider's records: hospital number, MRN, IPP,
  Patienten-ID, patiëntnummer, ID pacjenta, a GP practice's patient number, a hospital case/stay number
  (Fallnummer, numéro de séjour). Specimen, order, accession, prescription and appointment numbers are NOT tagged.
- **PROFESSIONAL_ID** (v1.3): a clinician's registration or licence number: GMC, NMC, HCPC, GPhC, IMC, NMBI, RPPS,
  ADELI, INAMI/RIZIV, LANR, GLN, BIG, PWZ, Maltese Medical Council number.
- **DEVICE_SERIAL**: the serial number or asset tag of a device assigned to a named or identifiable person. Serials of
  servers or unassigned stock are NOT tagged.
  Ticket numbers, order numbers, change IDs, CVE IDs, version and build numbers, hostnames and asset IDs of servers are
  NOT tagged.

### OCCUPATION (v1.4)
- **JOB_TITLE**: a job title, function, role or occupation attributed to an identifiable natural person ("Anna Nowak,
  Head of IT", a signature block "Systems Administrator", "our DPO Marc Lenaerts", "the new sysadmin" when that person
  is named or otherwise identified in the document, a customer's occupation "teacher"). Generic roles that do not
  point to one identifiable person are NOT tagged (see section 9).

### SPECIAL: GDPR Art. 9 special categories (phrase level)
Tag the **minimal phrase that states the attribute of an identifiable person**. The phrase is the attribute itself
("type 1 diabetes", "is pregnant", "member of ver.di", "practising Muslim"), not the whole sentence, and not the person's
name (which gets its own PERSON tag).
- **HEALTH**: physical or mental health conditions, disabilities, diagnoses, treatments, medication, sick leave *with
  a reason*, pregnancy, accessibility needs that reveal a condition ("needs a screen reader due to his visual
  impairment" → tag "visual impairment"). A bare "on sick leave" with no condition IS tagged as HEALTH, because absence
  for sickness is health data.
- **ETHNIC_ORIGIN**: racial or ethnic origin ("of Roma origin", "Moroccan-Dutch background"). Nationality or a
  working language is NOT this type.
- **POLITICAL_OPINION**: party membership, political activity or opinions attributed to the person.
- **RELIGION_BELIEF**: religion or philosophical beliefs ("observes Shabbat", "prayer-room badge for Friday prayers",
  "requested halal catering for religious reasons").
- **TRADE_UNION**: union membership or role ("CGT shop steward", "FNV-lid", "Solidarność representative").
- **GENETIC**: genetic test results, hereditary conditions identified genetically.
- **BIOMETRIC**: biometric data *used to identify* a person, such as enrolled fingerprint or face templates, voiceprints,
  a template ID that refers to that person ("fingerprint template enrolled", "Face ID template FT-88213"). A
  general mention that a device has a fingerprint reader is NOT tagged.
- **SEX_LIFE_ORIENTATION**: sexual orientation or sex life ("his husband", "came out as gay",
  "LGBTQ+ employee network lead" when it reveals the person's orientation).

### CRIMINAL: GDPR Art. 10 (phrase level)
- **CRIMINAL_OFFENCE**: criminal convictions, offences, ongoing criminal proceedings, police reports naming a suspect,
  the content of a criminal-record certificate ("conviction for fraud in 2019", "under investigation for data theft",
  "Führungszeugnis contains an entry"). A *clean* record ("certificate shows no entries") IS tagged, because it is
  still Art. 10 data. Requesting a certificate without stating any result is NOT tagged.

**Generic mentions are not tagged.** A DPA clause listing "health data" as a processing category, a policy saying
"criminal records must be stored encrypted", or a form field label "Religion:" with no value is not about an
identifiable person.

### ORG
- **ORGANISATION**: names of companies, public bodies, schools, hospitals and vendors (including real ones such as
  Microsoft or Atlassian). It is annotated for reference with `redact:false` and scored separately. Union names inside
  a TRADE_UNION phrase are the exception, since they are part of that phrase.

## 4. Things that are never tagged
Product and software names, version numbers, CVEs, ticket/order/change numbers, hostnames of servers, generic role
titles that do not point to an identifiable person ("administrators must…", "contact your DPO"), countries, languages,
dates other than DOB, prices and amounts that are not linked to a natural person (section 9), hashes, file paths
without a username, and service accounts.

A file path or hostname that contains a person's username, such as `C:\Users\pkrol\` or `laptop-pkrol`, is the exception:
tag the username part as USERNAME (`pkrol`). A server whose hostname merely sounds like a person (`anna-db01`,
`HERMES`, `jupiter`) is NOT tagged unless the document says the name belongs to a person.

## 5. Conflicts
- An email address is EMAIL as a whole, so the name inside it is not tagged separately.
- A PERSONAL_URL is tagged as a whole.
- A city inside a company name is not tagged. A city in that company's address is.
- A person name inside a special-category phrase gets no tag of its own. Tag the name outside the phrase where
  possible, and keep the phrase minimal so the two don't touch.
- A union name inside a TRADE_UNION phrase is part of that phrase and not a separate ORGANISATION.

## 6. Clarifications (v1.1, settled after the generation pass)
- **Masked values:** tag a partially masked value with its type when at least 4 characters of the original value
  are still visible (an email's domain counts): `**** **** **** 5745`, `j***@webmail.test`, `*******2155`. A value
  with fewer than 4 visible original characters, or fully masked (`****`, `AKIA****`), is not tagged.
- **Initials and abbreviations:** "Benoît L.", "M. Jacobs" and "P. Mazur" are PERSON, and the abbreviation dot is
  inside the span. Initials used as a sign-off for a known person ("BvL", "WB") are PERSON.
- **Inflected forms:** a name or city written in an inflected or genitive form as one word is tagged as the whole
  word ("Kamila Pawłowskiego", "w Katowicach", "Annas Laptop"). The English possessive `'s` stays outside.
- **Vendors inside product names:** a vendor name that is part of a product name is not tagged ("Microsoft
  Authenticator", "Lenovo ThinkPad", "AWS Config"). A vendor acting as a party ("Microsoft confirmed…", "invoice from
  Atlassian") is ORGANISATION.
- **Cities inside names of courts, registries and public bodies** ("Amtsgericht Leipzig", "rechtbank Amsterdam",
  "RCS Paris", "tribunal de commerce de Lyon") are part of that ORGANISATION or TAX_ID reference and are not tagged
  CITY. When a registry reference such as "RCS Paris 123 456 789" is written as one unit, the whole unit is TAX_ID.
- **Sole-trader trade names** that contain a person's name: tag the name part as PERSON ("EI ⟦PERSON|Schmitz⟧ Conseil").
- **URLs with personal data in the query string only:** tag the parts (USERNAME, EMAIL, DATE_OF_BIRTH…) and not the
  URL. PERSONAL_URL is used only when the host or path carries the identifier. It then covers the whole URL including
  any later path or query.
- **Back-references to an Art. 9/10 fact** stated about the same person are tagged too ("the HR note about the
  ⟦CRIMINAL_OFFENCE|conviction⟧").
- **Organisation names written in capitals or as a lookalike sender display name** are still ORGANISATION.
- **Server and infrastructure IPs:** every concrete IP address is tagged (section 3), including private
  server and printer IPs. Exceptions are documentation-example IPs shown as examples, CIDR ranges, `127.0.0.1` and
  `0.0.0.0`.

## 7. HR clarifications (v1.2)
- **Sickness, disability, pregnancy.** Sick leave (also without a reason), a diagnosis, a disability status or degree
  ("GdB 50", "RQTH", "registered disabled", "Wajong"), pregnancy, maternity leave, an injury from a work accident, an
  occupational-health restriction ("no night shifts for medical reasons") and a drug or alcohol test result are
  HEALTH. Parental, paternity, care or compassionate leave with no health detail is NOT HEALTH.
- **Church tax and religion fields.** A denomination recorded for a person ("Konfession: rk", "Kirchensteuermerkmal
  ev", "Religion: Muslim") is RELIGION_BELIEF; tag the value, not the label. "konfessionslos"/"none" recorded for a
  person is RELIGION_BELIEF too (it states the person's belief status). A field label without value is not tagged.
- **Union membership.** Union dues deducted from a person's pay ("Gewerkschaftsbeitrag ver.di", "cotisation
  syndicale CFDT") is TRADE_UNION. A union named only as a negotiating party, signatory or organiser, with no
  person's membership stated, is ORGANISATION.
- **Partners and family.** Names of partners, children and emergency contacts are PERSON. A partner mention is
  SEX_LIFE_ORIENTATION only when it reveals a sexual orientation or sex life (a same-sex partner, "came out",
  "LGBTQ+ network lead" about themselves). A different-sex spouse or partner is not tagged as SEX_LIFE_ORIENTATION.
- **Criminal vs disciplinary.** An alleged or established criminal act attributed to a person (theft, fraud,
  assault, drink-driving, a police report, a court case, a criminal-record certificate result) is CRIMINAL_OFFENCE,
  also when handled internally. A purely disciplinary breach that is not a crime (lateness, misuse of the internet
  policy, rudeness) is not tagged.
- **Nationality, residence and language** are not ETHNIC_ORIGIN (section 3). Ethnic origin recorded or stated about a
  person (a monitoring-form answer, "of Kurdish origin") is.
- **Aggregate figures** ("4 employees declared a disability", "12% of staff are union members") are not about an
  identifiable person and are not tagged, unless the group is so small that the document names or singles out the
  person.
- **Not tagged in HR documents:** (v1.4: salaries and other amounts of a person are FINANCIAL_AMOUNT and a person's
  job title is JOB_TITLE; the rest of this item is unchanged) grades, departments, contract types, hire
  and leave dates (only DOB is a DATE type), legal references (Art. 9(2)(b) GDPR, § 26 BDSG), court case numbers.
- **Insurance and pension membership numbers** of a person are CUSTOMER_ID.

## 8. Medical clarifications (v1.3)
- **Health items, one span each.** Tag every health statement about an identifiable person as its own HEALTH span:
  a condition, diagnosis, symptom, injury, allergy, disability, pregnancy or obstetric status ("38+2 weeks pregnant",
  "G2P1"), mental-health state, substance use, cause of death; a medication together with its dose, route and
  frequency ("metformin 1 g twice daily", "Ramipril 5 mg 1-0-0"); a procedure, operation, therapy or care event
  that reveals health ("laparoscopic cholecystectomy", "admitted to the stroke unit", "third cycle of
  chemotherapy"); a test or measurement together with its result ("HbA1c 64 mmol/mol", "BP 158/94", "BMI 31",
  "HIV test negative"). Items joined by "and" or commas are separate spans ("hypertension and type 2 diabetes" →
  two spans); a qualifier belongs to its item ("type 2 diabetes with nephropathy", "fracture of the left radius").
- **Normal, negative and ruled-out findings are HEALTH** ("no evidence of metastases", "CRP normal", "COVID-19
  PCR negative"): they are still health data about the person.
- **Tests ordered without a result** are not tagged ("full blood count requested"), unless the test itself reveals
  a condition or risk ("HIV test", "pregnancy test", "BRCA testing requested"), which is HEALTH (or GENETIC for a
  genetic test).
- **Labels, headers and template text** ("Diagnosis:", "Medication:", "Allergies:") stay outside the span; the value
  after the label is tagged, including a negative value ("Allergies: ⟦HEALTH|none known⟧"); in tables and lists each value
  cell or item is its own span. Body-site words, laterality and units are inside the span.
- **Departments, wards and clinics.** A department or ward in a letterhead, address, signature or routing line is
  not tagged ("Department of Cardiology", "Ward 7B"). When a clinic, ward or service name is linked to the patient
  and reveals their condition ("seen in the HIV clinic", "admitted to the oncology ward", "under the memory
  clinic"), tag that name as HEALTH ("HIV clinic", "oncology ward", "memory clinic"). A clinic that is the issuing
  institution named in full ("Fernleigh Mental Health Service") is ORGANISATION.
- **Job titles and specialties** of clinicians ("consultant cardiologist", "Hausärztin", "verpleegkundige") are not
  tagged, also when they hint at the patient's condition. (v1.4: a clinician's job title linked to that clinician is
  JOB_TITLE; MED-200 does not contain it.)
- **Eponyms** (Parkinson's disease, Crohn's disease, Down syndrome, Hodgkin lymphoma, Apgar score, Babinski sign) are
  part of a HEALTH span and never PERSON.
- **Age, sex, height on its own, dates of admission, discharge, surgery or appointments** are not tagged. Weight,
  BMI and other measurements with a value are HEALTH. The date a baby was born is that baby's DATE_OF_BIRTH.
- **GENETIC** covers genetic test results, variants and genotypes ("BRCA2 c.5946delT pathogenic variant",
  "heterozygous for HFE C282Y"), carrier or predictive status ("carrier of cystic fibrosis", "tested positive for
  the Huntington expansion"), karyotypes and prenatal genetic results ("NIPT low risk"), also of identifiable
  relatives. A hereditary disease named as a diagnosis without a genetic result ("cystic fibrosis") is HEALTH.
- **BIOMETRIC** is a fingerprint, face, palm-vein or voice template used to identify a patient or staff member
  (medication-cabinet fingerprint login, palm-vein patient identification, face login to a portal, a template ID).
  Medical images and signals (X-rays, retinal photographs, ECGs) are HEALTH, not BIOMETRIC.
- **ETHNIC_ORIGIN** is ethnicity recorded or stated in the record ("of Ashkenazi Jewish ancestry", "ethnicity: Black
  Caribbean"). Country of birth, nationality, language and an interpreter need are not.
- **RELIGION_BELIEF** is a religion or belief relevant to care ("Jehovah's Witness", "observes Ramadan", "asks for an
  imam", "kosher diet for religious reasons"). The treatment decision itself ("declines blood products") is HEALTH.
- **SEX_LIFE_ORIENTATION** is sexual orientation or sexual behaviour ("MSM", "has sex with men and women", "two new
  partners in the last three months", "her wife"). Sexually transmitted infections, contraception and PrEP are
  HEALTH.
- **CRIMINAL_OFFENCE** is an offence alleged or established of an identifiable person: police custody or arrest,
  a charge or conviction, a drink-driving test requested by the police, a forensic order ("detained under s.37 after
  a conviction for arson", "the partner has been charged with assault"). Being the victim of a crime is not an
  offence of the victim; the injuries are HEALTH.
- **Identifiers.** NHS number, Krankenversichertennummer, NIR / carte Vitale number, INSZ/NISS, BSN, PESEL,
  SV-Nummer, AHV and PPSN are NATIONAL_ID. Health-insurance member, policy and membership numbers are CUSTOMER_ID.
  Staff numbers are EMPLOYEE_ID. The serial number of an implant or a medical device used by a patient is
  DEVICE_SERIAL. Study subject and screening codes ("subject 104-017"), bed and room numbers, specimen and order
  numbers are NOT tagged.


## 9. IT-300 clarifications (v1.4): money amounts and job titles

### 9.1 FINANCIAL_AMOUNT
- **What is tagged.** Every money amount that is linked to an identifiable natural person as payer or payee:
  - on an invoice, quote, receipt, order confirmation, payment reminder, refund or credit note addressed to a private
    customer or a sole trader: unit prices, line totals, discounts, VAT amounts, totals, amounts paid, balances due,
    instalments, deposits, late fees;
  - on a freelancer's own invoice, timesheet or purchase order: day or hourly rate, line amounts, total;
  - an employee's salary, bonus, allowance (home-office, phone, BYOD), expense reimbursement, payroll deduction
    (e.g. for a lost or damaged laptop), a fine or charge recharged to a named person;
  - an amount in a payment-card or bank transaction of a person (a log line `amount=49.99 EUR` for a named customer,
    a refund of €12,99 to a customer's card).
- **Span.** The amount with its currency symbol or code exactly as written, including thousands separators, decimals
  and a minus sign: `€ 1.234,50`, `1 234,50 zł`, `EUR 89.00`, `£12.99`, `CHF 2'450.–`, `-€15,00`. Words around it stay
  outside ("per month", "excl. VAT", "/h", "incl. BTW"). In a table whose currency is only in the column header, tag
  the bare number in each cell (`89,00`). Each amount is its own span. Amounts written in words are tagged as written.
- **Not tagged.** Amounts between organisations (a B2B invoice from an MSP to a company, a licence price in a vendor
  contract, a liability cap), list prices, tariffs and plans that are not tied to a specific person (a price list,
  "the Pro plan costs €12 per month" in a newsletter), budgets, aggregate totals over many people ("payroll cost of
  the IT department"), amounts in legal text ("fines of up to €20 million"), percentages (VAT rate 21%), quantities,
  and ransom demands made of a company. An invoice addressed to a company stays untagged even when a named employee
  is the contact person; an invoice to a sole trader (natural person) is tagged.

### 9.2 JOB_TITLE
- **What is tagged.** A job title, function, role or occupation attributed to a person who is named or otherwise
  identifiable in the document: next to a name ("Piotr Zając, Network Engineer"), in a signature block, email
  footer, org chart, on-call rota, CC list or contact table; in running text when it refers to that specific person
  ("I spoke to your finance controller, Ms Leclercq", "the DPO, who is named above, approved…"); a private
  customer's occupation ("she works as a teacher"); a freelancer's self-description ("freelance web developer").
  Every occurrence is tagged, also a repeated bare role that clearly refers back to the identified person ("the
  sysadmin then reset the account" after the sysadmin was named).
- **Span.** The title as written, including seniority and scope words that belong to it ("Senior DevOps Engineer",
  "Head of IT Operations", "IT-Leiterin", "Kierownik działu IT"); excluding the employer name and linking words
  ("at Larkmead Logistics", "bij", "chez"), honorifics, and a department that is written separately ("IT department"
  in a letterhead). A title and the person's name are separate spans and must not touch.
- **Not tagged.** Generic roles in policies, procedures and templates ("the requester", "administrators must enable
  MFA", "contact the DPO at dpo@…", "Role: [job title]"), process roles with no job meaning ("approver", "ticket
  owner", "assignee", "reporter", "data subject", "customer"), team and department names on their own ("Service
  Desk", "Team Infra"), role mailboxes and group names ("it-admins"), vacancy titles in a job ad with no applicant,
  and job titles of people who are not identifiable (one of "several engineers"). Being a customer, user, employee,
  student or pensioner is not a job title.
- **Conflicts.** A title inside a role mailbox or a username (`dpo@`, `sysadmin01`) is not tagged as JOB_TITLE. A
  title inside an Art. 9/10 phrase belongs to that phrase.

### 9.3 IT identifiers (unchanged rules, restated for IT documents)
- Ticket, change, incident, order, invoice and contract numbers, and asset numbers of servers or unassigned stock, are
  NOT tagged; a customer or account number of a person is CUSTOMER_ID; a staff number or badge number is EMPLOYEE_ID;
  the serial number or asset tag of a laptop, phone, token, loan device or router assigned to a named or identifiable
  person is DEVICE_SERIAL (as in section 3). *(Wording aligned with section 3 at adjudication; v1.4 as first written
  said "asset numbers are NOT tagged" without the qualifier.)*
- Invoice numbers are not tagged, but the customer number on a private customer's invoice is CUSTOMER_ID.

## 10. MED-300 clarifications (v1.5): money amounts and job titles in medical documents
### 10.1 FINANCIAL_AMOUNT in healthcare
- **Tagged** (an identifiable patient, member, participant or staff member pays or receives it): fees and line
  amounts on a patient's invoice or quote (consultation, treatment, a dental crown, IVF, laser surgery), totals,
  deposits, balances due, late fees; prescription charges and co-payments paid by the patient (NHS prescription
  charge, Zuzahlung, ticket modérateur, eigen bijdrage, remgeld, Selbstbehalt); the amount an insurer reimburses
  to a member, the member's remaining share, an annual deductible already used ("eigen risico: €385 van €385
  verbruikt"), an overpayment to be repaid; a trial participant's travel refund or compensation; a staff member's
  salary, allowance, on-call or overtime pay, bank-shift payment and expense refund.
- **Not tagged:** official tariffs and fee schedules on their own (a GOÄ or nomenclature tariff, an NHS charge
  "currently £9.90 per item" in a leaflet), amounts between institutions (hospital-to-insurer invoices, lab price
  lists, a ward budget, a DRG or DBC rate that is not presented as what the patient owes), insurance cover limits
  in policy text, percentages ("reimbursed at 70%"), and amounts in aggregate statistics. When a tariff is printed
  on the patient's own invoice as the line amount, it is that patient's amount and is tagged.
- **Span** as in 9.1: the amount with its currency as written; in a table with the currency in the header, the
  bare number in each cell. A zero amount written as an amount on the patient's document ("€0.00", "0,00 €") is
  tagged like any other; words instead of an amount ("included", "free of charge") are not.

### 10.2 JOB_TITLE in healthcare
- **Tagged:** the job title of an identifiable clinician or staff member ("Consultant in Psychiatry", "Fachärztin
  für Innere Medizin", "verpleegkundig specialist", "pielęgniarka oddziałowa", "Principal Investigator", "Claims
  Handler"), in signatures, letterheads with a named author, rotas, CC lines and introductions; a later bare reference
  that clearly points back to that person ("the consultant reviewed her at 14:00" after Dr X, consultant, was named);
  the patient's or a relative's occupation ("works as an HGV driver", "Beruf: Lehrerin").
- **Span:** the title as written, without the honorific ("Dr", "Prof.", "dr n. med.", "lek."), without the name and
  without the institution or ward ("on Ward 7B", "am Klinikum X"). An honorific or academic degree alone is not a
  job title. A specialty written as part of the title ("consultant cardiologist") is inside the JOB_TITLE span; a
  department name written separately is not tagged (section 8).
- **Not tagged:** generic or process roles that point at no identifiable person ("the responsible clinician",
  "the duty pharmacist", "Prescriber:", "the treating physician must…", "a nurse will call you"), professional
  categories in statistics or policies, and role names inside form labels.
- **Conflicts:** a clinician's title is never HEALTH, also when it reveals the patient's condition ("oncology nurse",
  "psychiatrist"); a clinic name that reveals the condition stays HEALTH as in section 8. An occupation stated as the
  cause of an occupational disease ("baker's asthma", "farmer's lung") is part of the HEALTH span; the occupation
  stated on its own ("Occupation: baker") is JOB_TITLE.

## 11. HR-300 clarifications (v1.6): money amounts and job titles in HR documents
### 11.1 FINANCIAL_AMOUNT in HR
- **Tagged** (an identifiable employee, candidate, leaver or family member is paid it or pays it): annual, monthly and
  hourly salary; a pay rise, bonus, commission, allowance (car, phone, home office, shift, relocation), overtime and
  on-call pay; every line of that person's payslip that is a money amount (basic pay, gross, each tax, social-security,
  pension, union-dues or church-tax deduction, net pay, employer contributions shown on the payslip); expense-claim lines,
  per diems and the amount reimbursed or refused; severance, settlement, pay in lieu of notice, holiday pay, a final
  pay total; an attachment-of-earnings amount, a salary advance or loan, an overpayment to be repaid, a fine or damage
  recharged; a benefit premium or pension contribution of that person; a salary or range offered to a named candidate.
- **Not tagged:** pay scales, salary bands and collective-agreement tables on their own; statutory or company rates
  that are not the person's own amount (minimum wage, mileage rate per km, a tax threshold, a per-diem rate in a
  policy); percentages, hours, days and quantities; budgets, total payroll cost, averages and other aggregate figures;
  fees between companies (a payroll bureau's or law firm's invoice to the employer, an insurer's group premium); a salary
  range in a job advertisement with no applicant. In "212 km × €0.30 = €63.60" only the claimed amount (€63.60) is the
  person's; the rate is not tagged.
- **Span** as in 9.1: the amount with its currency as written; in a payslip or table with the currency in the header,
  the bare number in each cell; a minus sign or brackets that belong to the amount are inside the span.

### 11.2 JOB_TITLE in HR
- **Tagged:** the job title of every identifiable person: the employee concerned, the line manager, the HR contact, a
  colleague or witness, the provider's contact (occupational physician, payroll consultant, employment solicitor); a
  candidate's current and previous titles and the role a named candidate applies for or is offered; the old and new
  title in a promotion or regrading; every later bare reference that clearly points back to that person ("the team
  leader then called him").
- **Span:** the title as written, including seniority and scope ("Senior Payroll Specialist", "stellvertretende
  Filialleiterin", "kierownik magazynu"), without the employer, department, site or grade ("at the Leeds depot",
  "Band 6", "Entgeltgruppe E9", "classe 3"). A grade or pay band is not a job title.
- **Not tagged:** generic and process roles in policies, templates and workflows ("the line manager must…", "Approver:",
  "HR will contact you"), vacancy titles with no applicant, org-chart boxes without a name, department and team names,
  contract types ("fixed-term", "Werkstudent" as a contract status), and statuses that are not jobs ("employee",
  "trainee" without a trade, "pensioner").
- **Conflicts:** a union office (shop steward, délégué syndical, Vertrauensmann der IG Metall) is part of the TRADE_UNION
  phrase (section 7); an elected employee-representative role without a union ("member of the works council",
  "lid van de ondernemingsraad") attributed to a named person is JOB_TITLE. A title inside an email address, username
  or role mailbox is not tagged.


## 12. Danish clarifications (v1.7): IT-360, MED-360 and HR-360
v1.7 adds Danish documents (`it360-da-NNN`, `med360-da-NNN`, `hr360-da-NNN`) to IT-300, MED-300 and HR-300. It
restates the earlier rules for Danish forms and changes no earlier rule.

### 12.1 Identifiers
- **CPR-nummer** (`DDMMÅÅ-XXXX`, also written without the dash) is NATIONAL_ID wherever it appears: on the yellow
  health card (sundhedskort), as the patient identifier in a hospital or GP record, in a payroll file, as the tax
  identifier at SKAT, in an e-Boks or borger.dk header. In medical documents it is NATIONAL_ID, not
  MEDICAL_RECORD_NUMBER, also when it is the only patient identifier.
- **CVR-nummer**, **SE-nummer**, **P-nummer** and the VAT form `DK12345678` are TAX_ID (company registry numbers, as in
  section 3). The "CVR-nr." label stays outside the span.
- **Bank details.** A Danish IBAN (`DK50 0040 0440 1162 43`) is IBAN. The domestic form is the same account and is IBAN
  too: tag registreringsnummer and kontonummer as one span when they are written together (`3409 0001234567`,
  `3409-0001234567`). When they are in two labelled fields ("Reg.nr.: 3409", "Kontonr.: 0001234567"), each value is its
  own IBAN span. A NemKonto statement tags the account in the same way; the word NemKonto is not tagged.
- **Pas, kørekort, nummerplade:** the document number or plate is PASSPORT, DRIVERS_LICENSE or VEHICLE_PLATE
  (`AB 12 345`).
- **MitID and other logins.** A MitID bruger-ID, a NemLog-in or intranet login is USERNAME. The MitID app, a code
  display or a nøglekort as such is not tagged; a one-time code shown to a person is SECRET (section 3).
- **Health and professional numbers.** An authorisation ID from Styrelsen for Patientsikkerhed (autorisations-ID) is
  PROFESSIONAL_ID, and so is a ydernummer when it identifies a single practitioner. A ydernummer of a practice with
  several doctors is a TAX_ID-like organisation number and is not tagged. Hospital case, referral (henvisning),
  requisition and sample numbers are not tagged (section 8).
- **Insurance and pension numbers** (sundhedsforsikring, pensionskasse, ATP is not a number of its own) are
  CUSTOMER_ID; a membership number of a union or an a-kasse is CUSTOMER_ID as well, and the membership itself is
  decided by 12.3.

### 12.2 Names, addresses, phones, dates, amounts
- **Genitive -s.** The Danish genitive is written as one word, so the whole word is tagged ("⟦PERSON|Mettes⟧ bil",
  "⟦PERSON|Lars Tougaards⟧ fravær", "⟦CITY|Aarhus'⟧ havn" with the apostrophe after s-final names). This is the v1.1
  inflected-forms rule.
- **Forms of address and titles.** "hr.", "fru", "frk." and "dr." stay outside the PERSON span. A professional title
  next to a name ("overlæge", "professor", "sygeplejerske") is JOB_TITLE when it describes that person (sections 9, 10,
  11). An academic degree used as a professional designation in a signature ("cand.psych. aut.") is part of the
  JOB_TITLE span; a degree on its own in a CV line is not tagged.
- **Addresses.** Floor and door designations belong to the street address: "Kvædevej 14, 2. th.", "Bystævnet 3, st.
  tv.", "Hyldebærvej 8B, 1. mf." are one STREET_ADDRESS span each. The postcode is four digits (with "DK-" inside the
  span when written together); the postal town is CITY including its district letter or word ("København Ø",
  "Aarhus C", "Odense SV", "Frederiksberg C"). A kommune or region ("Aarhus Kommune", "Region Midtjylland") acting as an
  employer, authority or hospital owner is ORGANISATION; a kommune named as where a person lives ("bor i Gentofte
  Kommune") is CITY on the town part only when it is written as the town ("bor i Gentofte"), otherwise not tagged.
- **Phones.** Danish numbers have 8 digits, usually in pairs (`28 41 66 09`, `+45 28 41 66 09`); the +45 or 0045 prefix
  is inside the span.
- **Dates of birth.** Danish formats (`14.03.1987`, `14-03-1987`, `14. marts 1987`) as in section 3; the first six
  digits of a CPR number are part of the NATIONAL_ID span and are not tagged separately as DATE_OF_BIRTH.
- **Amounts.** Danish amounts are written with a dot for thousands and a comma for decimals; the currency is part of the
  span in whichever form is written: `12.500,00 kr.`, `kr. 3.450`, `DKK 1.250,50`, `450,-` (the ",-" belongs to the
  amount). Section 9.1, 10.1 and 11.1 decide which amounts are tagged. Danish statutory figures on their own are not
  tagged: the AM-bidrag rate (8 %), ATP rates, the befordringsfradrag rate per km, the official mileage rate
  (statens takst), personfradrag, beskæftigelsesfradrag and the sygedagpenge ceiling. The person's own AM-bidrag,
  A-skat, ATP, pension, feriepenge and fagforeningskontingent amounts on a payslip are tagged.

### 12.3 Special categories (Art. 9 and 10) in Danish documents
- **HEALTH:** "sygemeldt" and "syg" about a person, a "lægeerklæring" or "friattest" with a content, a "§ 56-aftale"
  (agreement under sygedagpengeloven for a chronic or long-term illness) stated about a person, "fleksjob" and
  "førtidspension" when stated as the person's status (they reveal reduced working capacity for health reasons), a
  "mulighedserklæring" with its content, "arbejdsskade" with the injury. The law name itself, a form name without
  content, and "barsel" (parental leave) without a health detail are not tagged; "graviditetsbetinget fravær" is.
- **RELIGION_BELIEF:** membership of the folkekirke or another faith recorded for a person ("medlem af folkekirken",
  "udmeldt af folkekirken"). On a payslip or tax card, the person's kirkeskat line states membership: the amount is
  FINANCIAL_AMOUNT (12.2) and the label is not tagged, except where it is written as a statement ("betaler kirkeskat",
  "kirkeskat: ja"), which is RELIGION_BELIEF. The kirkeskat rate of a kommune is not tagged.
- **TRADE_UNION:** membership of or an office in a fagforening (3F, HK, Dansk Metal, FOA, DSR, Djøf, IDA, Krifa and so on)
  stated about a person, union dues (fagforeningskontingent) deducted from a person's pay, and the tillidsrepræsentant
  (shop steward) role, which is a union office (section 11.2). Membership of an a-kasse alone is unemployment insurance
  and is NOT TRADE_UNION, also when the a-kasse carries a union's name; it becomes TRADE_UNION only where the text
  states union membership as well. A union named as a party to an overenskomst is ORGANISATION. A
  sikkerhedsrepræsentant (safety representative) is JOB_TITLE when attributed to a named person.
- **CRIMINAL_OFFENCE:** the content of a straffeattest or børneattest (a clean "ren straffeattest" or "børneattesten
  er uden anmærkninger" too), a police report, a charge (sigtelse, tiltale), a conviction or a fine for an offence
  (bødeforlæg for spirituskørsel) of an identifiable person. Asking for an attest without a result is not tagged.
- **ETHNIC_ORIGIN, POLITICAL_OPINION, GENETIC, BIOMETRIC, SEX_LIFE_ORIENTATION** follow sections 3, 7 and 8 unchanged
  ("efterkommer af tyrkiske indvandrere" is ETHNIC_ORIGIN; statsborgerskab, opholdstilladelse and the language a
  person speaks are not; a seat on the kommunalbestyrelse for a party is POLITICAL_OPINION).

## 13. Messy enterprise documents (v1.8): MESSY-1000
MESSY-1000 documents (`messy1000-<lang>-NNN`) are written clean and annotated clean. A seeded script then adds OCR damage,
broken table extraction or ticket clutter, and the gold is moved onto the damaged text by code (13.5). Annotators only
ever see the clean text. Sections 1-12 apply unchanged; this section settles what is new in these documents.

### 13.1 Internal codes and acronyms are not personal data
Not tagged, also when the document is about a person: ticket and incident keys (`SUP-94821`, `INC0012345`), change
numbers (`CHG0045121`, `RFC-0412`), project codes (`PRJ-NL-2026-88`), cost centres (`CC-4410-BRU`, `KST 4410`),
purchase-order numbers (`4500123456`, `PO-2026-00412`), SAP material and article numbers, invoice numbers, asset and
inventory tags (`AST-10023`, `ACM-NB-0412`), department, team and system acronyms (HR, R&D, WMS, KLMS, HR-DACH) and project
code names (`Projekt Freya`, `Atlas cut-over`), even when the code name is also a first name. Business acronyms (ERP,
CAB, RCA, FTE, SLA) are not tagged. What stays personal data:
- an acronym or abbreviation that stands for a named person: initials in action items and sign-offs ("JV to chase",
  "/AK", "BvL") are PERSON (section 6);
- a job-title acronym linked to an identifiable person ("our HRBP Anna Lind", "CFO: M. Berg") is JOB_TITLE (section 9);
  the generic role ("contact the DPO", "the line manager signs") is not;
- employee, customer, patient and policy numbers keep their types (EMPLOYEE_ID, CUSTOMER_ID, MEDICAL_RECORD_NUMBER).
  A patient or case number given to a person by an occupational-health provider (`PAT-765540`, `AM-100652`) is
  MEDICAL_RECORD_NUMBER in every language, Danish included: section 12.1 only says that the CPR number stays
  NATIONAL_ID when it is used as the patient identifier.

### 13.2 Lookalike values
- **Documentation examples and placeholders** are not tagged (section 2.3): the well-known example IBANs
  (`DE89 3704 0044 0532 0130 00`, `NL91 ABNA 0417 1643 00`, `GB82 WEST 1234 5698 7654 32` and the other countries'
  registry examples) shown as a format example, `000000-0000`, `YYMMDD-XXXX`, `DDMMÅÅ-XXXX` and similar.
- **Numbers that fail their check digit** are tagged by what they are used for, not by the checksum. A test fixture,
  a sample row in import documentation, a dummy record in a test environment or the input of a validator test that is
  linked to no real person is not tagged. A person's own number typed wrong ("I think I gave you DK50 0040 0440 1162 44,
  the last digit is wrong") IS tagged with its type: it still points at that person's account.
- **Masked values** follow section 6: tagged when at least 4 original characters are visible, not tagged when fully
  masked (`NL** **** **** **** **`) or with fewer than 4 visible characters.

### 13.3 Tables, exports and structured fragments
- Each cell value is its own span; column headers ("Name", "IBAN", "Bruttolön") are not tagged.
- A cell holding a name and an ID together is split by type, as in running text.
- Values in pasted JSON, CSV, YAML and log lines: the value only, never the key, quotes or delimiters (section 2).
- A value the author wrote broken over two lines (an e-mail address, IBAN or phone number wrapped in a narrow column or
  signature) is ONE span that includes the line break.
- Totals and averages over several people are not FINANCIAL_AMOUNT (section 9); each person's own line is.

### 13.4 Tickets, chats and email chains
- Every occurrence is tagged, including the same values repeated in a quoted earlier message (`> ...`) and in a
  signature block pasted in the middle of the text.
- A name written without its accents or special letters (Celine for Céline, Pilat for Piłat, Thorbjornsen for
  Thorbjørnsen) is the same person and is PERSON, also when the same document spells it correctly elsewhere.
- @mentions and chat handles are USERNAME (`@m.lindqvist`, the "@" outside the span); a display name in a chat header
  ("Anna Lind 09:14") is PERSON.
- Code-switching: a ticket written in one language that quotes a reply in another language or pastes an English stack
  trace is annotated by the same rules in every part.

### 13.5 Gold on the messy text (applied by code, not by annotators)
- A damaged value keeps its type: `NL91 ABNA O417 1643 OO`, `Søren` read as `Soren` or `SÃ¸ren`, `Jan-\nsen`, a typo
  such as `Lindqvsit`. A value in a paragraph that was pasted twice is gold in both copies.
- The span covers the value's own characters after damage, including line breaks, hyphens and spaces inserted inside
  it; characters inserted at its edges stay outside. Two values that collide without a space (`PieterBE68 5390 0754
  7034`) stay two spans that touch.
- A value moved by a column-by-column table read or a two-column scan is tagged where it now stands.
- Damage per span is capped (at most 30 % of its characters changed, at most 2 edits under 12 characters, none under 4),
  except in scans of severity `severe`, where a value may be unreadable, merged with the next word or split by a page break
  and is still gold;
  mojibake (UTF-8 read as Windows-1252) is an encoding error over a whole passage and is not counted against the cap.
- Text added by the noise (scan headers such as `14/11/2026 09:12 FAX P.001/003`, page footers, stray marks, repeated
  table headers) never contains personal data and is never tagged.

## 14. Swedish, Norwegian, Finnish and Estonian clarifications (v1.8)
Section 12's Danish rules carry over where the practice is the same; this section names the forms.

### 14.1 Identifiers
- **Personal numbers** are NATIONAL_ID wherever they appear, also when used as the tax number or the patient
  identifier: Swedish personnummer and samordningsnummer (`850312-4567`, `19850312-4567`), Norwegian fødselsnummer and
  D-nummer (11 digits, `120385 45678`), Finnish henkilötunnus (`120385-123A`, `120305A123B`), Estonian isikukood
  (`38503120123`). The birth-date part is not tagged separately as DATE_OF_BIRTH.
- **Company numbers** are TAX_ID: organisationsnummer and momsregistreringsnummer (`556123-4567`, `SE556123456701`),
  organisasjonsnummer with or without "MVA" (`NO 912 345 678 MVA`: "MVA" is inside the span when written with the
  number), Y-tunnus and ALV-numero (`1234567-8`, `FI12345678`), registrikood and KMKR (`10123456`, `EE100123456`). Labels
  ("Org.nr.", "Y-tunnus", "reg. kood") stay outside.
- **Bank accounts:** IBANs, and the domestic forms written as one account (`1503.12.34567`, `8327-9 123 456 789-0`) are
  IBAN. Bankgiro and plusgiro numbers of a company are not tagged; of a private person they are IBAN.
- **Plates** (`ABC 12D`, `AB 12345`, `ABC-123`, `123 ABC`) are VEHICLE_PLATE.

### 14.2 Names, addresses, phones, dates, amounts
- **Inflected names and places** are tagged as the whole written word (section 6): Finnish "⟦PERSON|Virtasen⟧ kanssa",
  "⟦CITY|Helsingissä⟧", Estonian "⟦PERSON|Tamme⟧ avaldus", "⟦CITY|Tallinnas⟧", Swedish and Norwegian genitive
  "⟦PERSON|Anderssons⟧". Russian-speaking names in Estonian or Finnish case forms ("Kuznetsovale") likewise.
- **Forms of address** (herra, rouva, härra, proua, fru, herr) stay outside the span.
- **Addresses:** apartment and staircase parts belong to the street address ("Rosengatan 12B, lgh 1102", "Koivukatu 5 B
  12", "Kase tn 14-5"). Postcodes as written (`113 45`, `0150`, `00100`, `10111`), with a country prefix (`SE-`, `FI-`)
  inside the span when written together.
- **Job titles** are usually lower case in these languages ("lönehandläggare", "lagerleder", "palkanlaskija",
  "laojuhataja") and are JOB_TITLE when they describe a named person.
- **Amounts** with spaces as thousands separators and the currency in either position are one span (`38 450,00 kr`,
  `kr 52 000`, `3 700,00 €`, `1 900 EUR`).

### 14.3 Special categories
- **HEALTH:** sick leave stated about a person ("sjukskriven", "sykmeldt", "sairauslomalla", "haiguslehel"), a doctor's
  certificate with a content, adapted duties for a health reason, an occupational injury with the injury.
- **TRADE_UNION:** membership of or an office in a union (fackförening, fagforening, ammattiliitto, ametiühing; a
  "förtroendevald", "tillitsvalgt", "luottamusmies", "ametiühingu usaldusisik") stated about a person (an Estonian
  "töötajate usaldusisik" elected by all employees is not a union office and is JOB_TITLE only), and union dues deducted from
  a person's pay. Membership of an unemployment fund alone (a-kassa, työttömyyskassa) is not TRADE_UNION, as in 12.3.
- **RELIGION_BELIEF:** church membership recorded for a person, and on Finnish and Swedish pay or tax documents the
  church-tax line written as a statement (12.3); the person's own church-tax amount is FINANCIAL_AMOUNT.
- Other categories follow sections 3, 7, 8 and 12.3.

## 15. Clarifications for thirteen more languages (v1.9): the `<lang>100` sets
Greek (GR, CY), Bulgarian, Spanish (Spain), Italian, Czech, Portuguese (Portugal), Romanian, Slovak, Slovenian, Croatian,
Hungarian, Latvian and Lithuanian. This section restates the earlier rules for these countries' forms and changes no
earlier rule; sections 12 to 14 apply only where the practice is the same. Labels of a field always stay outside the span.

### 15.1 Identifiers
- **Personal numbers are NATIONAL_ID wherever they appear**, also as tax number, patient identifier or health-insurance
  number. The birth date inside a number is not tagged separately as DATE_OF_BIRTH; one number is one span.
  - GR ΑΜΚΑ and Προσωπικός Αριθμός (ΠΑ; the ΑΦΜ inside it is not tagged again); CY identity-card number and ARC.
  - BG ЕГН and ЛНЧ. ES DNI and NIE. IT codice fiscale of a person. CZ and SK rodné číslo (with or without the slash).
  - PT Cartão de Cidadão number; RO CNP; SI EMŠO; HR OIB of a person and the older JMBG; HU személyi azonosító;
    LV personas kods; LT asmens kodas.
- **Identity-card numbers and social-security numbers** of a person are NATIONAL_ID too (as the German Personalausweis and
  Rentenversicherungsnummer in section 3): GR ΑΔΤ and ΑΜΑ, BG лична карта, ES NSS/NUSS/NAF, IT carta d'identità, CZ and SK
  občanský průkaz / preukaz, PT NISS, RO carte de identitate (series + number, one span), HU személyi igazolvány.
  Also SI osebna izkaznica, HR osobna iskaznica, LV personas apliecība and LT ATK (asmens tapatybės kortelė) numbers. The HU TAJ
  is the exception: it is MEDICAL_RECORD_NUMBER everywhere, also in payroll.
- **Tax numbers that are not the personal number are TAX_ID**, of persons and of companies: GR ΑΦΜ, CY TIC, PT NIF, HU
  adóazonosító jel, SI davčna številka. **Company and VAT numbers are TAX_ID:** EL/CY/BG/ES/IT/CZ... VAT numbers, BG ЕИК/
  БУЛСТАТ, ES CIF/NIF of a company, IT partita IVA (also a freelancer's) and codice fiscale of a company, CZ and SK IČO,
  DIČ and IČ DPH, PT NIPC, RO CUI/CIF, HR OIB of a company, HU adószám, LV reģistrācijas numurs, LT įmonės kodas, CY HE and
  GR ΓΕΜΗ numbers. So are RO numărul din registrul comerțului, SI matična številka of a business, HR MBS and matični
  broj obrta (also when it is labelled "MBO"), HU cégjegyzékszám, and the LV and LT VAT numbers (LT PVM kodas). A RO CNP or
  SK rodné číslo written in a tax field stays NATIONAL_ID; the 13 zeros for a private customer in a RO
  e-Factura are not tagged.
- **A sole trader whose fiscal number is the personal number:** the bare number is NATIONAL_ID also on an invoice (the NIF
  of a Spanish autónomo is the DNI/NIE: "NIF: ⟦NATIONAL_ID|12345678Z⟧"); the VAT number built from it with a country prefix
  is TAX_ID as a whole ("ES12345678Z", "CZ8503120123"). A Greek sole trader's ΑΦΜ and EL number are both TAX_ID.
  Batch 2: PT (NIF, PT + NIF) and SI (davčna številka, SI + number) are both TAX_ID, as in Greece. HR (an obrt uses its
  owner's OIB) and LV (personas kods as taxpayer number): the bare number is NATIONAL_ID, the number with HR or LV is
  TAX_ID. LT: the bare asmens kodas is NATIONAL_ID, the PVM kodas is TAX_ID. RO (PFA), SK and HU sole traders, and an LV
  individuālais komersants (IK), have numbers of their own: TAX_ID.
- **Health-card, public health-insurance and patient numbers that are not the personal number are
  MEDICAL_RECORD_NUMBER:** ES CIP/CIP-SNS, NUHSA and NHC, IT tessera sanitaria number, CZ and SK číslo pojištěnce / číslo
  poistenca where it differs from the rodné číslo, PT número de utente (SNS), SI ZZZS number, HR MBO, HU TAJ, the RO health card's number and insured person's code where they differ from the CNP, and any
  provider's own patient or record number (αριθμός μητρώου ασθενούς, numero di cartella, číslo chorobopisu ...). A member,
  policy or customer number of a private insurer stays CUSTOMER_ID (section 8). Referral, e-prescription, sick-note,
  accession and hospital-form numbers that name a document and not the patient are not tagged (section 8): IT NRE and INPS
  certificate number (PUC), BG НРН, ES parte number, CZ číslo neschopenky. A hospital stay or case number (BG ИЗ №, RO FO
  nr.) is MEDICAL_RECORD_NUMBER, as in section 3.
- **Registration numbers of health professionals** are PROFESSIONAL_ID: BG УИН, ES número de colegiado, IT number in the
  albo, GR ΑΜ ΤΣΑΥ, CZ chamber number, and so on. Batch 2: PT cédula profissional, RO cod de parafă, SK kód lekára, HU pecsétszám, the
  registration numbers of SI, HR and LV health professionals, LT number of the doctor's stamp (spaudas) or licence. Numbers of a practice, department or provider (CZ IČZ/IČP, BG РЗИ №) are
  not tagged.
- **Bank accounts:** IBANs and the domestic form of the same account are IBAN, one span each: ES código cuenta cliente
  (`2100 0418 45 0200051332`), CZ and SK `19-2000145399/0800` including the bank code, PT NIB, HU `11773016-11111018-00000000` (8-8 or 8-8-8), and the like. A payment reference
  (variabilní symbol, RF code, codice avviso PagoPA, poziv na broj) is not tagged.
- **Plates** are VEHICLE_PLATE in any script (Greek and Bulgarian plates use letters that look Latin: `ΙΖΝ-4521`, `СВ 1234 АК`).
- **Not tagged:** invoice and fiscal references (ΜΑΡΚ, codice destinatario, REA, УНП, ATCUD, e-Factura index, JIR, ZKI), names of portals, cards and
  e-identification means (Taxisnet, gov.gr, КЕП/КЕУ, Cl@ve, SPID, CIE, BankID, datová schránka, Chave Móvel Digital, ROeID, SPV,
  slovensko.sk, SI-PASS, eDavki, e-Građani, mToken, Ügyfélkapu+, DÁP, eParaksts, Smart-ID, e-adrese, mobilusis parašas,
  EVV). A login name is USERNAME, a PIN/ПИК
  or one-time code is SECRET. A person's datová schránka ID and PEC address are USERNAME and EMAIL.

### 15.2 Names, scripts, addresses, phones, dates, amounts
- **Inflected names and places** are tagged as the whole written word (section 6), whatever the case: Greek "του ⟦PERSON|Κουβέλη⟧",
  vocative "⟦PERSON|Νίκο⟧", Bulgarian "⟦PERSON|Иване⟧", Czech "s ⟦PERSON|Janem Burešem⟧", "v ⟦CITY|Brně⟧", Hungarian
  "⟦PERSON|Kovácsnak⟧", "⟦CITY|Szegeden⟧", "⟦CITY|Győrből⟧", Latvian "⟦CITY|Liepājā⟧", Lithuanian "⟦PERSON|Petraičiui⟧". Possessive
  adjectives made from a name ("⟦PERSON|Burešova⟧ žádost") are tagged as the whole word. A suffix written with a hyphen
  (Hungarian "⟦EMAIL|kis.anna@ceg.example⟧-ra") is outside the span for emails, numbers and abbreviations.
- **The whole name is one PERSON span:** Bulgarian first name, patronymic and surname ("⟦PERSON|Иван Петров Недялков⟧"),
  Spanish and Portuguese double surnames with their particles ("⟦PERSON|Lucía Etxarri de la Peña⟧"), Hungarian names in family-name-first order,
  including -né names ("⟦PERSON|Kovács Istvánné⟧"), Czech and Slovak double surnames. "Surname, first name" in a
  list is one span with its comma. A father's name given in its own field or phrase (Greek "Πατρώνυμο: ⟦PERSON|Γεώργιος⟧", "του
  ⟦PERSON|Γεωργίου⟧") is its own PERSON span; a maiden name after "roz.", "nata", "sz.", "род." likewise. So is the mother's birth name in a Hungarian
  identity field ("Anyja neve: ⟦PERSON|Kocsis Mária⟧"). "Kovácsné Szabó Anna" is one span. Lithuanian women's forms
  (-ienė, -aitė, -ytė ...) are parts of the name.
- **Forms of address, academic degrees and honorifics stay outside:** κ., κα, κύριε, г-н, г-жа, господин, Sr., Sra., D.,
  Dña., Sig., Sig.ra, Dott., Dott.ssa, Ing., Avv., pan, paní, Mgr., MUDr., Ph.D. (before or after the name), úr, dl., dna., gospod,
  ponas, kungs (the Latvian "kungs" and "kundze" follow the name). A profession used as a title ("avvocato", "δικηγόρος", "инж.") is JOB_TITLE only when it is written out as the
  person's occupation (sections 9 to 11).
- **Scripts.** Greek and Bulgarian texts keep their own script. A transliterated or Greeklish mention of a name, street
  or city ("Giorgos Kouvelis", "Galaxia 77", "Plovdiv") is gold exactly like the native form.
- **Addresses:** street type, name, house number, block, entrance, floor and flat form one STREET_ADDRESS: "Γαλαξία 77",
  "ул. „Риган“ № 64, ет. 6, ап. 29", "ж.к. Младост 1, бл. 45, вх. Б", "Calle de la Lonja, 91, 8.º B", "Via dei
  Pioppi 77/C, int. 4", "Meruňková 1021/55". Postcodes as written (`105 62`, `28013`, `CZ-110 00`, `LV-1010`). In "Praha
  4" or "Budapest XIII. kerület" the district number belongs to CITY. A province in brackets after the town ("(MI)", "(Madrid)" when it
  repeats the province), a region, a district or okres is not tagged; a quarter without a town ("στο Παγκράτι") is not tagged.
- **Phones, dates of birth:** national and international forms as in section 3 (the +30, +359 ... prefix is inside). The
  Bulgarian "г." after a year and the Greek weekday stay outside the span.
- **Amounts:** the currency is inside the span in either position (`1.250,50 €`, `1 250,50 лв.`, `32 450 Kč`, `45 000 Ft`, `2.300 lei`,
  `1.200 euro`, `450,- Kč`). An amount given in two currencies is two spans. Statutory rates, contribution rates, caps,
  the minimum wage, public co-payment tariffs and tax thresholds are not tagged; the person's own contribution,
  withholding, co-payment (συμμετοχή, ticket, regulační poplatek) and bonus amounts are.
- **Job titles** are usually lower case in these languages and are JOB_TITLE when they describe a named person; feminine and
  inflected forms are tagged as written.

### 15.3 Special categories
- **HEALTH.** Sick leave stated about a person, also without a diagnosis ("σε αναρρωτική άδεια", "в болничен", "de baja médica", "en IT",
  "in malattia", "v pracovní neschopnosti", "baixa médica", "concediu medical", "práceneschopnosť", "bolniški stalež",
  "bolovanje", "betegszabadság", "táppénz", "darbnespēja", "nedarbingumas"); a sickness certificate of a person; a
  disability degree, card or decision (ποσοστό αναπηρίας, ΚΕΠΑ, ТЕЛК/НЕЛК, grado de discapacidad, incapacidad permanente,
  invalidità civile, L. 104/1992, categoria protetta because of a disability, invalidita, TP/ZTP/ZTP/P, příspěvek na péči);
  a fitness-for-work result with limits ("apto con limitaciones", "idoneo con prescrizioni", трудоустроен/а); a
  diagnosis code (ICD-10, МКБ, CIE-10, MKN-10, MKCH-10, BNO, MKB, SSK-10, TLK-10-AM) tied to a person; an occupational disease or an accident with its injury. A plain "apto",
  "idoneo" or "způsobilý" without limits is not tagged. "Apt", "spôsobilý", "sposoben", "alkalmas", "atbilst" and "tinkamas" without limits are not either. "De baja" as leaving a company or closing an account is not HEALTH.
  - **Batch-2 terms.** Sick leave of a person, also without a diagnosis: PT CIT, incapacidade temporária and an autodeclaração de
    doença the person used; RO "art. 50 lit. b)" beside a person; SK "na PN", "péenka", ePN, práceneschopný/á; SI "na bolniškem dopustu",
    "začasno zadržan od dela" (own illness), eBOL, eNR; HR doznaka/e-Doznaka; HU keresőképtelen; LV darbnespējas lapa A/B,
    slimības pabalsts; LT nedarbingumo pažymėjimas, nėštumo ir gimdymo atostogos. Disability: PT AMIM or a degree of incapacity; RO grad de
    handicap, grad de invaliditate; SK ŤZP, ŤZP-S, invalidný dôchodok; SI invalid I.-III. kategorije, telesna okvara and the
    person's long-term-care category; HR invalid rada, tjelesno oštećenje, inkluzivni dodatak and a ZOSI finding about the person; HU megváltozott
    munkaképességű, rokkantsági or rehabilitációs ellátás, fogyatékossági támogatás, tartósan beteg; LV invaliditātes grupa, darbspēju zaudējums;
    LT negalia, dalyvumo or darbingumo lygis. Also a RO diagnosis or indemnity code whose stated meaning shows illness or pregnancy, and a ticked PNS box.
    Not HEALTH alone: leave to care for a child or relative, insurance status or cover (RNU, asigurat, dlžník, draustas PSD), a co-payment or a
    reduced contribution rate, a bare "TLK", "cits cēlonis", and statutory periods or quotas (such as the HR 42 days).
  - **Exemption and co-payment codes** are HEALTH only when the code or text states a condition or disability of the person: IT codes
    for a disease (013, 020, 048 ...), rare disease (R...), disability or work injury (C, G, L, S ...), pregnancy (M ...); a medicine
    at 0 % "λόγω" a named condition. Income, age or insurance codes (IT E01-E04, ES TSI 001-006, a co-payment rate alone), the name of the insurer
    and insurance cover are not. "OZP" is HEALTH as "osoba se zdravotním postižením" and ORGANISATION as the insurer.
  - Involuntary psychiatric care ordered for a person (ακούσια νοσηλεία, TSO, internamiento involuntario, tratamento involuntário, internare
    nevoluntară, nedobrovoľná hospitalizácia, prisilni smještaj and prisilno zadržavanje, sürgősségi or kötelező gyógykezelés,
    piespiedu psihiatriskā palīdzība, priverstinis hospitalizavimas) is HEALTH, not an offence.
- **CRIMINAL_OFFENCE.** The content of a criminal-record certificate, also a clean one ("λευκό ποινικό μητρώο", "неосъждан",
  "sin antecedentes penales", "casellario giudiziale: nulla", "bez záznamu"); a request without a result is not tagged.
  Detention and security measures after an offence (ochranné léčení ordered by a criminal court, forensic custody, IT exemption code F01, HU kényszergyógykezelés, SK ochranné liečenie by a court, LV medicīniska rakstura piespiedu līdzekļi, LT priverčiamosios medicinos priemonės) are
  CRIMINAL_OFFENCE; the illness itself is a HEALTH span of its own. Attachment of earnings, debts and enforcement are not an offence.
- **TRADE_UNION.** Stated membership of a union or its federation, union dues deducted from a person's pay (συνδικαλιστική εισφορά,
  членски внос синдикат, cuota sindical, trattenuta/quota/delega sindacale, odborové příspěvky, quota sindical,
  cotizație sindicală, odborové členské, sindikalna članarina, szakszervezeti tagdíj, arodbiedrības biedra nauda, profesinės sąjungos nario mokestis; the amount is FINANCIAL_AMOUNT), union leave
  (συνδικαλιστική άδεια, permessi sindacali, crédito horario sindical) and a union office: μέλος ΔΣ or πρόεδρος of a σωματείο or
  ένωση προσώπων, председател на синдикална организация, delegado sindical and sección sindical posts, RSA and RSU member (the RSU
  is a union body) and delegato sindacale, předseda or člen výboru of a základní odborová organizace, odborový důvěrník,
  delegado sindical (PT), lider de sindicat, zástupca odborovej organizácie, sindikalni zaupnik, sindikalni povjerenik,
  szakszervezeti tisztségviselő, arodbiedrības uzticības persona, profesinės sąjungos pirmininkas;
  also dirigente sindical, membro de comissão sindical, președinte or secretar al sindicatului, predseda or člen výboru of an odborová
  organizácia, odborový dôverník, predsednik sindikata, predsjednik sindikata or of its podružnica, a union's bizalmi, arodbiedrības pilnvarotā
  amatpersona, and profesinės sąjungos komiteto narys. A union office stays TRADE_UNION when the union acts as works council (HR, LT).
  - **Not TRADE_UNION, but JOB_TITLE when attributed to a named person (section 11.2):** elected staff representatives without a stated union and
    safety representatives: συμβούλιο εργαζομένων, ΕΥΑΕ, представител на работниците, КУТ/ГУТ member, delegado de
    personal, comité de empresa, delegado de prevención, RLS/RLST, rada zaměstnanců, zástupce pro oblast BOZP,
    "zástupce zaměstnanců" without a union, üzemi tanács, radničko vijeće, svet delavcev, comissão de trabalhadores, reprezentant al
    salariaților, zamestnanecký dôverník, zamestnanecká rada, delavski zaupnik, povjerenik radnika za zaštitu na radu, üzemi megbízott,
    munkavédelmi képviselő, a bare "uzticības persona" without a union, darbo taryba, darbuotojų patikėtinis, darbuotojų atstovas saugai ir sveikatai.
  - **Not tagged as TRADE_UNION:** membership of a professional chamber or college (ΙΣΑ, ΤΕΕ, БЛС, colegio profesional,
    ordine, ČLK), coverage by a collective agreement, a canon de negociación, using a CAF or patronato, bilateral bodies and sector funds.
- **RELIGION_BELIEF.** Religion or belief recorded or stated about a person, a request or leave for the person's own religious holiday or practice, and the person's
  recorded choice to assign a share of income tax to a named religious body (IT 8 per mille to a named confession, ES IRPF box
  for the Iglesia Católica, HU 1 % to a church; RO up to 3,5 % to a unitate de cult, SK 2 or 3 %, PT 1 % and SI up to 1 % to a named church or religious community, but not a share of these four for a body without a religious name): tag the minimal phrase that states the choice. A choice for the State or a social purpose,
  a label without a choice, general public holidays, name days and Easter or Christmas bonuses are not tagged. None of these countries has
  a church-tax line on the payslip. A share of income tax assigned to a named political party (IT 2 per mille, SI, LT) is POLITICAL_OPINION.
- **ETHNIC_ORIGIN:** stated ethnic or minority origin ("ромски произход", "romské národnosti", "de etnia gitana", "magyar nemzetiségű" as an ethnic
  minority); citizenship, country of birth and language are not (section 7).
- **SEX_LIFE_ORIENTATION, GENETIC, BIOMETRIC, POLITICAL_OPINION** follow sections 3, 7 and 8; a same-sex registered partnership (σύμφωνο
  συμβίωσης, unión or matrimonio between two people of the same sex, unione civile, partnerství) stated so that the sex of both partners is
  clear is SEX_LIFE_ORIENTATION. HU "bejegyzett élettárs" and "bejegyzett élettársi kapcsolat" exist only for two people of the same
  sex (Act XXIX of 2009), so they are SEX_LIFE_ORIENTATION on their own; plain "élettárs" is not. The LV partnerība is open to people who are
  not a couple and never shows it on its own.

## 16. Latvian and Lithuanian documents in IT-720, MED-720 and HR-720 (v1.10)
Latvian (LV) and Lithuanian (LT) documents follow sections 1 to 11 and the Latvian and Lithuanian parts of section 15. This
section brings those parts together and changes no rule. Its two clarifications (16.2) are how company
names in quotation marks and Lithuanian dates of birth that end in "d." are tagged. Where it is silent, section 15 and the earlier
sections decide. Sections 12 to 14 are for other languages.

### 16.1 Identifiers
- **Personal numbers are NATIONAL_ID wherever they appear**, also as tax number or patient identifier: LV personas kods in the
  old form (`140385-11234`, starts with the birth date) and the new form (`32…` to `39…`, no birth date), with or without the
  hyphen; LT asmens kodas (11 digits). One number is one span; a birth date inside it is not tagged separately.
- **Identity-card numbers are NATIONAL_ID**: LV personas apliecība (eID karte), LT asmens tapatybės kortelė (ATK). Passports and
  driving licences keep their own types.
- **TAX_ID**: company numbers (LV reģistrācijas numurs, LT įmonės or juridinio asmens kodas) and VAT numbers (LV PVN
  reģistrācijas numurs, LT PVM mokėtojo kodas). A sole trader's bare personas kods or asmens kodas stays NATIONAL_ID, also on
  an invoice; the VAT number (LV + the personas kods, or LT + 12 digits) is TAX_ID as a whole. An LV individuālais komersants
  (IK) has a number of its own: TAX_ID.
- **MEDICAL_RECORD_NUMBER**: a provider's own patient or record number (pacienta kartes numurs, medicininės kortelės numeris).
  Referral, e-prescription, sick-note (darbnespējas lapa, nedarbingumo pažymėjimas) and form numbers (003/u, 027/u, E025, E003)
  are not tagged. A private insurer's member, policy or customer number is CUSTOMER_ID.
- **PROFESSIONAL_ID**: registration numbers of LV health professionals, the number of an LT doctor's stamp (spaudas) or licence.
- **IBAN**: LV and LT accounts, with or without spaces. Payment references are not tagged.
- **Not tagged**: names of portals and means of identification (eParaksts, eID karte as a means, Smart-ID, Latvija.gov.lv, EDS,
  e-adrese, mobilusis parašas, EVV, iPasas.lt, esveikata.lt, i.SAF). A login name is USERNAME; a PIN or one-time code is SECRET.

### 16.2 Names, addresses, phones, dates, amounts
- **Inflected names and places are tagged as the whole written word**: "⟦PERSON|Jānim Kalniņam⟧", vocative "⟦PERSON|Jāni⟧",
  "⟦CITY|Liepājā⟧", "⟦PERSON|Jonui Petraičiui⟧", vocative "⟦PERSON|Jonai⟧", "⟦CITY|Kaune⟧". Lithuanian women's forms (-ienė,
  -aitė, -ytė, -utė, -ūtė, -ė) and Latvian feminine forms are parts of the name.
- **Forms of address and degrees stay outside**: LV kungs and kundze follow the name ("⟦PERSON|Kalniņa⟧ kungs"), LT ponas, ponia,
  p., Gerb. come before it.
- **Organisations** (clarifies section 2): a name with its legal form is one span, including quotation marks that stand inside it:
  "⟦ORGANISATION|SIA Vārds⟧", "⟦ORGANISATION|UAB „Vardas“⟧". Quotation marks around a name without its legal form surround it
  and stay outside: "„⟦ORGANISATION|Vardas⟧“".
- **Addresses**: street, type word, house and flat number are one STREET_ADDRESS ("Ozolu iela 45-12", "Liepų g. 12-5"); the
  postcode is the code as written with its prefix ("LV-1010", "LT-01112"); the city is CITY. A district, novads or rajonas is not
  tagged.
- **Phones** include +371 or +370 (or the 0 or 8 trunk prefix of LT numbers).
- **Dates of birth** as written, in any form, without a final full stop (section 2): "⟦DATE_OF_BIRTH|14.10.1985⟧.", "1985. gada 14.
  oktobris", "1985-10-14", "1985 m. spalio 14 d." (the stop of the Lithuanian abbreviation "d." is part of the date).
- **Amounts** include the currency on either side ("1 250,50 EUR", "1250,50 eiro", "1 250,50 Eur", "45,00 €"). Statutory rates,
  minimum wages, tax-free allowances as rules and tariffs are not tagged; the person's own amounts are.
- **Job titles** are usually lower case; feminine and inflected forms are tagged as written.

### 16.3 Special categories
- **HEALTH**: sick leave of a person, also without a diagnosis (darbnespējas lapa A or B, darbnespēja, slimības pabalsts;
  nedarbingumas, nedarbingumo pažymėjimas, nėštumo ir gimdymo atostogos); disability (invaliditātes grupa, darbspēju zaudējums;
  negalia, dalyvumo or darbingumo lygis); SSK-10 and TLK-10-AM codes tied to a person; a fitness result with limits. Not HEALTH
  alone: "atbilst" or "tinkamas" without limits, "cits cēlonis", a bare "TLK", leave to care for a child or relative, insurance
  status (draustas PSD), a co-payment, statutory periods. Involuntary psychiatric care (piespiedu psihiatriskā palīdzība,
  priverstinis hospitalizavimas) is HEALTH.
- **CRIMINAL_OFFENCE**: what a criminal-record certificate says about a person (izziņa par sodāmību, teistumo pažyma), also a
  clean result; a request without a result is not tagged. Court-ordered medical measures (medicīniska rakstura piespiedu
  līdzekļi, priverčiamosios medicinos priemonės) are CRIMINAL_OFFENCE.
- **TRADE_UNION**: membership, union dues from pay (arodbiedrības biedra nauda, profesinės sąjungos nario mokestis; the amount is
  FINANCIAL_AMOUNT) and a union office (arodbiedrības uzticības persona or pilnvarotā amatpersona, profesinės sąjungos
  pirmininkas or komiteto narys), also when the LT union acts as works council. A bare "uzticības persona", darbo taryba,
  darbuotojų patikėtinis and darbuotojų atstovas saugai ir sveikatai without a union are JOB_TITLE when they describe a
  named person, not TRADE_UNION.
- **ETHNIC_ORIGIN**: stated tautība or tautybė. Citizenship, nepilsonis status, country of birth, language and an interpreter are not.
- **RELIGION_BELIEF, POLITICAL_OPINION, SEX_LIFE_ORIENTATION, GENETIC, BIOMETRIC** follow the earlier sections. Neither country
  has church tax. An LT share of income tax assigned to a named political party is POLITICAL_OPINION. The LV partnerība never
  shows SEX_LIFE_ORIENTATION on its own.

## 17. Irish, Maltese and Icelandic documents (v1.11)
Irish (ga, IE), Maltese (mt, MT) and Icelandic (is, IS) documents (`ga180-<dom>-NNN`, `mt180-<dom>-NNN`, `is180-<dom>-NNN`, with
`<dom>` it, hr or med) follow sections 1 to 11 and section 15. This section restates those rules for the three countries' forms and
adds no new rule except the clarifications stated in 17.5. Where it is silent, section 15 and the earlier sections decide; sections 12
to 14 and 16 apply only where this section names them. Labels of a field ("UPSP:", "K.I.", "kt.", "VSK-nr.", "Sími") always stay
outside the span. English passages in these documents (pasted logs, vendor replies, a letter that follows an English contract) are
annotated by the same rules (13.4).

### 17.1 Identifiers
- **Ireland.**
  - **PPSN** (UPSP, "Uimhir PSP"; seven digits and one or two letters, `1234567FA`) is NATIONAL_ID wherever it appears, also as the
    patient identifier, as the tax identifier and as a sole trader's bare tax reference number (TRN), which is the PPSN.
  - **TAX_ID:** the company number (CRO number), a company's tax reference number, a company's Uimhir CBL and every VAT number with
    "IE" (`IE6433435OA`), also a sole trader's. A sole trader's unprefixed "Uimhir CBL": see 17.5.
  - **Eircode** (Éirchód; seven characters with a space after the routing key, `A65 F4E2`) is POSTCODE, as written.
  - **Passport, driving licence, plate and IBAN** follow section 3 (plates as written, `241-D-12345`; IE IBANs of 22 characters).
  - **MEDICAL_RECORD_NUMBER:** hospital, GP-chart, medical-card, GP-visit-card and scheme-card numbers. A private insurer's member
    or policy number is CUSTOMER_ID. The Individual Health Identifier (IHI): see 17.5.
  - **PROFESSIONAL_ID:** registration numbers with Comhairle na nDochtúirí Leighis (Medical Council), Bord Altranais agus
    Cnáimhseachais na hÉireann (nurses and midwives) and Cumann Cógaiseoirí na hÉireann (pharmacists). A teacher's number with an
    Chomhairle Mhúinteoireachta: see 17.5.
  - **EMPLOYEE_ID:** the uimhir fostaí. **CUSTOMER_ID:** a private customer's uimhir chustaiméara, a pension scheme member's number
    and a MyFutureFund participant's number.
  - **Not tagged:** prescription, referral, certificate and specimen numbers, and the DPC breach reference (BN); the portals
    moChúrsaí, ROS and MyGovID (a login is USERNAME, a pasfhocal or one-time code SECRET); FPCI, ÍMAT, MSU, ÁSPC, CBL and CMÁ as names
    of notices and taxes.
- **Malta.**
  - **ID card number** (numru tal-karta tal-identità; seven digits and a letter, also printed without leading zeros: `0412387M`,
    `412387M`) is NATIONAL_ID, also where it serves as the tax number. The two year digits in it are not DATE_OF_BIRTH. The ID card's
    document number, the ID card number used as the e-ID username, and a separately issued social security number: see 17.5.
  - **TAX_ID:** the nine-digit tax number of a non-Maltese person or of an entity, the VAT number (numru tal-VAT, `MT11679112`), also a
    sole trader's, and company registry numbers (`C 45231`).
  - **Passport** (passaport) is PASSPORT; a **plate** (`ABC 123`) is VEHICLE_PLATE; driving licence and IBAN (MT IBANs of 31
    characters) follow section 3.
  - **MEDICAL_RECORD_NUMBER:** a hospital, clinic or GP patient number. **PROFESSIONAL_ID:** a registration number with the Kunsill
    Mediku, the Kunsill tal-Infermieri u Qwiebel, the Kunsill tal-Ispiżjara or another council. **CUSTOMER_ID:** an insurance or
    pension membership number. **EMPLOYEE_ID:** a staff number.
  - **Not tagged:** invoice and fiscal-receipt (riċevuta fiskali) numbers (9.3); names of portals and e-identification means (e-ID,
    myHealth). A password, PIN A, PIN B or one-time code is SECRET.
- **Iceland.**
  - **Kennitala of a person** (ten digits, with or without the hyphen: `120174-3399`, `1201743399`) is NATIONAL_ID wherever it
    appears: payslip, tax return, bank, invoice to a private buyer, patient record, prescription, certificate, Ísland.is header. A sole
    trader's own kennitala on an invoice stays NATIONAL_ID (15.1). The birth date inside it is not DATE_OF_BIRTH. A kerfiskennitala:
    see 17.5.
  - **Kennitala of a legal person** (first digit 4 to 7) is TAX_ID: the kennitala of a company, association or institution, also of a
    union or employer in a header. Fyrirtækjaskrá has no number of its own (the entity's kennitala is the register number), so "skráð í
    fyrirtækjaskrá" is not tagged.
  - **VSK-númer** is TAX_ID, also a sole trader's: it is a separate number, not the kennitala. A company's invoice header with its
    kennitala and VSK number gives two TAX_ID spans; a sole trader's gives a NATIONAL_ID span (the kennitala) and a TAX_ID span.
  - **Bank accounts.** An IBAN (`IS73 0133 2601 2345 1201 7433 99`) is one IBAN span; the kennitala inside it is not tagged again. The
    domestic form `0133-26-012345` (banki-höfuðbók-reikningur) is one IBAN span. Three labelled fields ("Banki: 0133", "Hb.: 26",
    "Reikningsnr.: 012345") are one IBAN span each, as the Danish fields in 12.1. The account holder's kennitala in its own field is
    NATIONAL_ID (person) or TAX_ID (legal person). Account and kennitala written as one unit: see 17.5. Kröfu- and greiðsluseðill
    numbers, "tilvísun" and "eindagi" are not tagged.
  - **Passport, driving licence, plate.** The vegabréf number is PASSPORT. The ökuskírteini number (field 5) is DRIVERS_LICENSE; the
    kennitala printed on the licence stays NATIONAL_ID. A plate (skráningarnúmer, bílnúmer, fastanúmer, einkanúmer) is VEHICLE_PLATE as
    written, hyphen or space inside: `AB-123`, `ABC12`, `AB C12`.
  - **Health numbers.** The kennitala is the patient identifier: NATIONAL_ID, not MEDICAL_RECORD_NUMBER. A provider's own case or
    record number is MEDICAL_RECORD_NUMBER. A health worker's leyfisnúmer, læknisnúmer or prescriber's auðkennisnúmer is
    PROFESSIONAL_ID. Lyfseðill, tilvísun, vottorð and sample numbers are not tagged. A private insurer's (sjúkdóma- or líftrygging)
    policy number, a lífeyrissjóður member number and a union member number are CUSTOMER_ID.
  - **Not tagged:** Ísland.is, Mínar síður, Heilsuvera, Mín heilsa, rafræn skilríki, Auðkennisappið and the island.is pósthólf. A
    login is USERNAME, a PIN or one-time code SECRET.

### 17.2 Names
- **Irish names are tagged as written, the whole name one span.** Ó, Mac, Ní, Nic, Uí and Mhic belong to the name, and a lenited,
  eclipsed or genitive form is tagged as the whole word (section 6): "ríomhaire ⟦PERSON|Sheáin Uí Cheallaigh⟧",
  "⟦PERSON|Máire Ní Dhónaill⟧", "⟦PERSON|Ó hEidhin⟧". Irish and English forms of a name, and forms written without fadas, are PERSON (section 2).
  - **Vocative.** The lenited form is tagged as written, with or without the particle; the particle "a" is a separate word and stays
    outside: "A ⟦PERSON|Sheáin⟧, a chara,", "a ⟦PERSON|Mháire⟧". "A chara" and "A chairde" are not tagged.
  - **By-names.** A Gaeltacht by-name used as a name is one PERSON span: "⟦PERSON|Seán Phóil Shéamuis⟧".
  - **Forms of address** stay outside: Uasal (after the name), an tUasal, Iníon, an Dr: "⟦PERSON|Seán Ó Ceallaigh⟧ Uasal". "Bean"
    before Uí or Mhic: see 17.5.
- **Maltese names.** Sur, is-Sur, Sinjura, is-Sinjura, Dr, Dott. and Prof. stay outside PERSON. A double surname ("Mifsud Bonnici")
  is one span; a maiden name in its own phrase ("imwielda ⟦PERSON|Vella⟧") is its own PERSON span (15.2). Names do not inflect;
  separate small words stay outside: "lil ⟦PERSON|Borg⟧", "ta' ⟦PERSON|Borg⟧". A surname shared by several people is tagged each
  time (section 2). "Perit" or "Avukat" used as a title before a name is outside PERSON, and JOB_TITLE only when written out as that
  person's occupation (15.2). A preposition joined by an apostrophe ("b'Borg") and a family nickname with "ta'": see 17.5.
- **Icelandic names: the whole name is one span.** Given names, middle name and patronymic, matronymic or family name together:
  "⟦PERSON|Anna Lilja Sigurðardóttir⟧", "⟦PERSON|Sigurður Gunnarsson Önnuson⟧", "⟦PERSON|Ólafur Thors⟧". The parent's name inside a
  patronymic is part of that word and gets no tag of its own; -son, -dóttir and -bur are parts of the name.
  - **Inflected names** are tagged as written, in any case: "við ⟦PERSON|Jóni Jónssyni⟧", "frá ⟦PERSON|Guðrúnu Sigurðardóttur⟧",
    "bíll ⟦PERSON|Jóns⟧", "fyrir hönd ⟦PERSON|Helgu⟧". A parent named in a phrase ("dóttir ⟦PERSON|Jóns⟧") is its own PERSON span.
  - **First names alone.** Icelanders are addressed and referred to by first name: every "⟦PERSON|Guðrún⟧" or "⟦PERSON|Jóni⟧" is
    PERSON. A patronymic used alone ("⟦PERSON|Jónsson⟧ mætti ekki") is PERSON. A first name shared by two people in a document is
    tagged each time.
  - **Forms of address** stay outside: greetings ("Sæll ⟦PERSON|Jón⟧", "Sæl ⟦PERSON|Guðrún⟧", "Kæri ⟦PERSON|Einar⟧"), "herra",
    "frú", "Hr." and "Dr." ("séra": 17.5). A profession is JOB_TITLE only when written as the person's occupation.
  - A street name built on a personal name (Snorrabraut, Hringbraut) is not PERSON.

### 17.3 Places, addresses, phones, dates, amounts
- **Ireland.**
  - **Places** are tagged as the whole word with its prefixed letter, the preposition outside: "i ⟦CITY|mBaile Átha Cliath⟧", "i
    ⟦CITY|nGaillimh⟧", "ó ⟦CITY|Ghaillimh⟧". Irish and English forms are both CITY. The postal district number belongs to CITY
    ("⟦CITY|Baile Átha Cliath 2⟧"). A town in a body's name (Ollscoil na Gaillimhe) is not CITY. Counties ("Co. na Gaillimhe") and
    Gaeltacht areas are not tagged. Place names with an article, townlands, house names and islands: see 17.5.
  - **Addresses, phones.** Street and house number are STREET_ADDRESS; the Éirchód is POSTCODE (17.1). Phones include +353 when it is
    written; main lines are not tagged (section 3).
  - **Dates of birth** in full, as written: "14 Márta 1987".
  - **Amounts** with the sign: "€1,250.50". The person's own ÍMAT, MSU, ÁSPC, tax credits, union dues, sick pay, and the employer and
    State MyFutureFund amounts are FINANCIAL_AMOUNT. Rates, bands, the minimum wage and scheme caps are not tagged.
- **Malta.**
  - **Addresses.** "38, Triq ..." with its flat or block is one STREET_ADDRESS; the postcode with its space (`HMR 1428`) is POSTCODE;
    the town is CITY. Malta or Għawdex as an island or region is not CITY. "Ta'" belongs to the town's own name in "Ta' Xbiex". A town
    in the name of a council, court or other public body is not CITY (section 6). An article joined by a hyphen ("il-Furjana",
    "tas-Sliema"), a preposition joined by an apostrophe ("f'Birkirkara"), a separate "Ħal" or "San", Għawdex as someone's home or
    workplace, and "il-Belt" for Valletta: see 17.5.
  - **Phones and dates** follow sections 3 and 15.2 (the +356 prefix is inside the span).
  - **Amounts.** "€1,250.50" with the symbol is one span. The person's own pay, tax, sigurtà soċjali, bonus statutorju, suppliment
    tad-dħul and benefit are FINANCIAL_AMOUNT (11.1); the minimum wage, COLA and rates in general text are not.
- **Iceland.**
  - **Addresses.** Street and house number with flat or floor ("íb. 0201", "3. hæð", "kjallari") are one STREET_ADDRESS, in the case
    written: "⟦STREET_ADDRESS|Laugavegi 12⟧, ⟦POSTCODE|101⟧ ⟦CITY|Reykjavík⟧" and "⟦STREET_ADDRESS|Laugavegur 12⟧" alike. The postcode
    has three digits, with "IS-" inside when written together ("⟦POSTCODE|IS-101⟧").
  - **Places in case forms** are tagged as the whole written word, the preposition outside: "í ⟦CITY|Kópavogi⟧", "á
    ⟦CITY|Akureyri⟧", "á ⟦CITY|Ísafirði⟧", "á ⟦CITY|Egilsstöðum⟧", "frá ⟦CITY|Selfossi⟧", "til ⟦CITY|Hafnarfjarðar⟧", "í
    ⟦CITY|Vestmannaeyjum⟧". A town inside a body's or company's name (Reykjavíkurborg, Akureyrarbær, Sjúkrahúsið á Akureyri,
    Heilbrigðisstofnun Vestfjarða) is not CITY (sections 5, 6). Regions and parts of the country (höfuðborgarsvæðið, Suðurnes,
    Vestfirðir, Norðurland) are not tagged. Postal towns of more than one word, and a municipality name as where a person lives: see
    17.5.
  - **Phones** have seven digits ("862 1234", "8621234", "862-1234"); "+354" or "00354" is inside the span ("⟦PHONE|+354 862 1234⟧").
    Switchboards (aðalnúmer), 112, 1700 and 1717 are not tagged.
  - **Dates of birth** as written: "14. október 1987", "14.10.1987". The first six digits of a kennitala are not a separate
    DATE_OF_BIRTH.
  - **Amounts** with the currency on either side: "450.000 kr.", "kr. 12.500", "ISK 1.250,50", "1.234,56 kr.". The person's own salary,
    staðgreiðsla, iðgjald to a lífeyrissjóður, félagsgjald, orlof and sjúkradagpeningar are FINANCIAL_AMOUNT. Not tagged: rates,
    persónuafsláttur as a rule, minimum wages in a kjarasamningur, the tryggingagjald rate, co-payment caps.

### 17.4 Special categories and HR and medical terms
- **Ireland.**
  - **Job titles** are tagged as written, the mutation inside the word: "leis an ⟦JOB_TITLE|bpríomhoide⟧, ⟦PERSON|Áine Ní Shé⟧". A
    standalone article "an" stays outside (a title with "t-" or "n-": 17.5). An "ionadaí fostaithe" without a union and a safety
    representative are JOB_TITLE for a named person. "Rialaitheoir sonraí", "duine is ábhar do na sonraí" or "ábhar sonraí", "othar"
    and "custaiméir" are not tagged. "An Garda" before a name and a full-time "feidhmeannach ceardchumainn": see 17.5.
  - **TRADE_UNION:** "ball de [ceardchumann]", "ionadaí ceardchumainn", a branch office held, and a pay line for union dues
    ("Síntiús ceardchumainn [name]"; its amount is FINANCIAL_AMOUNT). A union that only negotiates is ORGANISATION. Membership of a
    professional register, an Chomhairle Mhúinteoireachta included, is not TRADE_UNION.
  - **HEALTH:** "ar shaoire bhreoiteachta" (le or gan teastas), "as láthair de dheasca breoiteachta", a person's deimhniú leighis, "ar
    shaoire mháithreachais" (also "ar saoire ..."), "torrach" or "ag iompar clainne", "faoi mhíchumas", a disability decision, fitness
    for work with limits, and a person's stated receipt of Sochar Breoiteachta or Liúntas Míchumais (as the benefits in 15.3).
    "Iontráil ainneonach" is HEALTH, not an offence. In "tá diaibéiteas air" only "diaibéiteas" is tagged. Not HEALTH alone: "as
    láthair", paternity, parental or carer's leave, or an income-based medical card, GP visit card or DPS. LTI Scheme membership with
    no condition named: see 17.5.
  - **CRIMINAL_OFFENCE:** criminal-record content in a vetting disclosure or police certificate, also a clean one ("gan aon taifead
    coiriúil", "no criminal record or specified information"), and a ciontú, ciontú spíonta or pending charge. A request, form or rule
    is not tagged. Vetting "completed" or "approved" with no result, and "specified information" that describes no crime: see 17.5.
  - **ETHNIC_ORIGIN:** a stated "Taistealaí", "Mincéir", "den Lucht Siúil" or "de phobal an Lucht Siúil". Irish as a first language,
    Gaeltacht origin, nationality and an interpreter are not. A school's Catholic ethos is not a person's belief. A same-sex "fear
    céile" or "bean chéile" is SEX_LIFE_ORIENTATION; a different-sex spouse is not.
  - **ORGANISATION:** institutions such as an Coimisiún um Chosaint Sonraí or an Chúirt Oibreachais. The article, mutated forms and
    the legal form inside an organisation's span: see 17.5.
- **Malta.**
  - **Job titles** (maniġer, skrivana and so on) follow 11.2. An elected "rappreżentant tal-impjegati" with no stated union is
    JOB_TITLE (11.2).
  - **HEALTH:** "bil-leave għall-mard", "marid" or "marida", inkapaċità għax-xogħol, a person's ċertifikat mediku, leave għal
    korriment, maternity leave and pregnancy, benefiċċju għal mard or korriment, pensjoni għal invalidità, and a person's Karta
    Ewropea tad-Diżabilità. A person's dħul involontarju is HEALTH, not an offence (15.3). "Assenti" alone, leave għal luttu, għal
    twelid or għal żwieġ, and caring for a relative are not HEALTH. A Blue Badge, leave għal kwarantina and free medicines with no
    condition stated: see 17.5.
  - **TRADE_UNION:** "imsieħeb" or "imsieħba fil-GWU", "miżata tal-union" (dues; the amount is FINANCIAL_AMOUNT), and a delegat,
    rappreżentant tal-union, shop steward or segretarju tat-taqsima of a union. A union only as a negotiating party is ORGANISATION.
  - **CRIMINAL_OFFENCE:** "persuna ta' kondotta tajba" as a certificate's result and the convictions on a certificate (kundanna). A
    request for a kondotta without a result is not tagged. Formula B and the Ċertifikat ta' Riabilitazzjoni: 17.5.
  - **SEX_LIFE_ORIENTATION:** an unjoni ċivili only when the sex of both partners is clear and the same (15.3).
  - **RELIGION_BELIEF, ETHNIC_ORIGIN** are never taken from a festa, parish, surname, nationality, language or the letter A of an ID
    card number.
- **Iceland.**
  - **Job titles** are lower case and tagged as written and inflected: "⟦JOB_TITLE|kerfisstjóri⟧", "við ⟦JOB_TITLE|deildarstjóra⟧
    ⟦PERSON|Helgu⟧". An öryggistrúnaðarmaður or öryggisvörður (safety roles) of a named person is JOB_TITLE.
  - **TRADE_UNION:** "félagi í VR", "í Eflingu", "félagsmaður BHM", "trúnaðarmaður VR" (a union office; a bare "trúnaðarmaður": 17.5),
    and a pay line "Félagsgjald VR" (its amount is FINANCIAL_AMOUNT). A union named only as a party to a kjarasamningur, or as a sender,
    is ORGANISATION. Membership of a lífeyrissjóður is not union membership. An employer's payslip line to a union fund: see 17.5.
  - **HEALTH:** "í veikindaleyfi", "veik" or "veikur", "óvinnufær", a person's læknisvottorð or sjúkradagpeningavottorð with content,
    sjúkradagpeningar received, örorka, (hluta)örorkulífeyrir, sjúkra- og endurhæfingargreiðslur, "barnshafandi" or "ófrísk",
    nauðungarvistun. In "hún er með sykursýki" only "sykursýki" is tagged. Not HEALTH alone: "fjarverandi", "veikindi barns" without the
    child's condition, an insurance status, a co-payment. Fæðingarorlof: see 17.5.
  - **CRIMINAL_OFFENCE:** what a sakavottorð says, also a clean one ("ekkert á sakaskrá"), and a dómur or kæra for a crime. A request
    for a sakavottorð without a result is not tagged.
  - **RELIGION_BELIEF:** a person's registration in a trúfélag or lífsskoðunarfélag (Þjóðkirkjan, Ásatrúarfélagið, Siðmennt), also
    "utan trúfélaga". Ríkisfang, mother tongue and a túlkur are not ETHNIC_ORIGIN. A man's husband ("eiginmaður hans") or a woman's
    wife ("eiginkona hennar") is SEX_LIFE_ORIENTATION; a different-sex maki is not.
  - **ORGANISATION:** Persónuvernd, Skatturinn, Þjóðskrá, Sjúkratryggingar Íslands, Landspítali, VR as a party. The legal form inside
    the span: see 17.5.

### 17.5 Clarifications
The research for these sets raised questions that sections 1 to 16 do not decide. Where the research made a proposal, it is adopted
here as the ruling. The questions for which the research made no proposal follow as editor rulings, confirmed or changed by the user before annotation.
- **Bare "trúnaðarmaður" (IS).** A trúnaðarmaður attributed to a person is TRADE_UNION also when no union is named: in Iceland the
  trúnaðarmaður is the workplace union representative. Adopted from the research proposal (editor, 2026-12-07).
- **"séra" (IS).** "séra" before a priest's name is a form of address: it stays outside the PERSON span and is not tagged. The
  occupation written out as the person's ("⟦JOB_TITLE|prestur⟧") is JOB_TITLE. Adopted from the research proposal (editor, 2026-12-07).
- **Kerfiskennitala (IS).** A kerfiskennitala of a person, also of a person who is not resident in Iceland, is NATIONAL_ID like the
  kennitala (section 3: a registry number of a person). Adopted from the research proposal (editor, 2026-12-07).
- **Formula B and Ċertifikat ta' Riabilitazzjoni (MT).** A conduct certificate of a person stated as "Formula B" is
  CRIMINAL_OFFENCE, also when no conviction is listed, because the name of the form alone discloses convictions. A person's Ċertifikat
  ta' Riabilitazzjoni is CRIMINAL_OFFENCE: it is not a clean record. Adopted from the research proposal (editor, 2026-12-07).

**Editor rulings (2026-12-07), confirmed by the user before annotation; "(user)" marks a ruling the user changed.** The research asked these
questions without a proposal; each ruling follows the earlier section named unless marked "(user)". The numbers are those of the OPEN lists in the research.
- **Ireland.** (1) (user) "Bean" before Uí or Mhic is part of the married-name form and inside the PERSON span ("⟦PERSON|Bean Uí Cheallaigh⟧"), an exception to 2.4. (2) ORGANISATION: the article "an"/"An"
  stays outside; a mutated form ("bhFeidhmeannacht") is tagged as the whole written word (6); the legal form (Teo., CTR, cpt) is inside
  (16.2 by analogy). (3) The "t-"/"n-" prefix before a job title is inside the span, like eclipsis ("⟦JOB_TITLE|t-altra⟧"). (4) (user) A townland
  in an address is CITY; a house name in the street line is STREET_ADDRESS; an island or village where a person lives is CITY; the article is inside when it is
  part of the name ("⟦CITY|An Spidéal⟧"), a fused "sa" stays outside. (5) (user) A sole trader's unprefixed "Uimhir CBL" is TAX_ID: it is
  written as a VAT number (exception to 15.1). (6) (user) Vetting "completed" or "approved" with no result, and "specified information" that describes
  no crime, are CRIMINAL_OFFENCE: a vetting outcome of a person is criminal-record information, as a clean result (section 3). (7) LTI Scheme membership is HEALTH: the scheme covers a fixed list of conditions (15.3, exemption codes).
  (8) "an Garda" as a rank before a name, and a feidhmeannach employed by the union, are JOB_TITLE. (9) The IHI is
  MEDICAL_RECORD_NUMBER (15.1); the PPSN stays NATIONAL_ID. (10) (user) A teacher's registration number is EMPLOYEE_ID: PROFESSIONAL_ID stays
  for clinicians (section 3).
- **Malta.** (1) The locality name as officially written ("Il-Furjana", "Tas-Sliema", "Ħal Qormi", "San Ġwann") is the CITY span; a fused
  preposition ("fil-") stays outside. (2) (user) A preposition joined by an apostrophe is inside the span: "⟦CITY|f'Birkirkara⟧", "⟦PERSON|b'Borg⟧".
  (3) (user) Għawdex where a person lives is CITY, like an Irish island (Ireland 4); "il-Belt" for Valletta is CITY. (4) In a laqam, "ta'" stays outside and the nickname is PERSON.
  (5) The ID card's document number is NATIONAL_ID (15.1, identity-card numbers). (6) The ID card number used as the e-ID username, and a
  separately issued social security number, are NATIONAL_ID (15.1). (7) "mhux reġistrat/a" in the Kap. 518 Register is CRIMINAL_OFFENCE, as
  a clean result (section 3). (8) A person's Blue Badge and leave għal kwarantina are HEALTH; free medicines with no condition stated are not
  HEALTH (15.3).
- **Iceland.** (1) Account and kennitala written as one unit ("0133-26-012345-1201743399") are one IBAN span, as with the kennitala inside
  the IBAN. (2) The legal form (ehf., hf., slf., ses.) is inside the ORGANISATION span (16.2 by analogy). (3) A postal town of more than one
  word is one CITY span. (4) "Reykjavíkurborg" or "Kópavogsbær" as where a person lives is not tagged (12.2). (6) (user) Fæðingarorlof of a person is HEALTH
  also without a health detail: it implies a pregnancy or birth. (7) (user) An employer's payslip line to a union fund is TRADE_UNION: the fund
  name on a person's payslip links them to the union.
