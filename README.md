# SAP Security Best Practices Knowledge Base
A community-driven repository of SAP Security, Authorization, Basis Security, Cloud Security, API Security, AI Security, and Compliance best practices.



---

# Table of Contents 
- [Introduction](#introduction)
- Security Governance
- Identity and Access Management
- Authorization Management
- Authentication Security
- [Risk Analysis](#risk-analysis)
  - [X] [Critical Actions](#critical-actions)
  - [X] [Segregations of Duty](#segregations-of-duty)
- SAP Basis Security
- SAP Hana Security
- SAP Fiori Security
- SAP BTP Security
- SAP Cloud Application Security
  - [X] Cloud-security-checklist.md
  - [X] Security on SAP ECS (RISE) 
- API and Integration Security
- Monitoring and Threat Detection
- [Vulnerability and Patch Management](#vulnerability-and-patch-management)
- AI Security for SAP
- Incident Response
- [SAP Security Baselines](#sap-security-baselines)
  - [X] sap-security-baseline.md
  - [X] system-hardening-checklist.md
- [SAP Security Platform](#sap-security-platform)
- [Control Catalog](docs/Control-Catalog.md)
- [SAP Penetration Test](#sap-penetration-test)
- [SAP Security Community and Knowledge Sources](#sap-security-community-and-knowledge-sources)
- [Quick Reference Library](#quick-reference-library) 
- [Contributing](#contributing)
- [Disclaimer](#disclaimer)

---
# Introduction
## **Objectives**
- Share SAP Security best practices
- Establish security baseline recommendations
- Provide implementation guidance
- Support auditors, architects, and administrators
- Encourage community collaboration


## **Audience**
- SAP Security Consultants
- SAP Basis Administrators
- IAM Teams
- Security Architects
- Auditors
- Compliance Officers
- CISOs


## Guiding Principles
- Least Privilege
- Separation of Duties
- Zero Trust
- Secure by Design
- Defense in Depth
---

# Security Governance

## Security Policy Framework

- Information Security Policy
- Access Control Policy
- Password Policy
- Emergency Access Policy (PAM/FireFighter)
- Logging and Monitoring Policy


## Security Metrics

- Privileged Users
- SoD Violations
- Critical Authorizations
- Patch Compliance
- Audit Findings

---

# SAP Security Architecture

## Landscape Design

- Development
- Quality Assurance
- Pre-Production
- Production

## Network Segmentation

- Internal Zone
- DMZ
- SAP Router
- Reverse Proxy

## Secure Transport Management

- Transport Approval Workflow
- Emergency Transports
- Change Management Controls

## Environment Segregation

- Developer Separation
- Administrator Separation
- Production Access Restrictions

---

# Identity and Access Management

## User Lifecycle Management (JML)

### Joiner
- User Provisioning
- Initial Access Assignment

### Mover
- Access Review
- Role Adjustment

### Leaver
- Access Removal
- User Locking

## Identity Governance
- Role Ownership
- Access Certification
- Quarterly Reviews

## Privileged Access Management
- Firefighter IDs
- Emergency Access
- Session Monitoring
- Approval Workflow

---

# Authorization Management

## Authorization Concepts

- Least Privilege
- Need-to-Know
- Role-Based Access Control

## Role Design Standards

### Single Roles
Task/Functional Roles (Single Roles) is the atomic unit of role design. 
A role contains a limited, highly specific set of transaction codes (T-codes) or Web Dynpros required to perform exactly one business task (e.g., Maintain Vendor Master or Approve Purchase Orders).

### Composite Roles
Real-world business titles mapped to HR profiles. 
A composite role contains zero native transactions. 
It acts purely as a container bundling multiple Functional and Enabler roles together (e.g., "US Accounts Payable Clerk")

### Conceptual Framework: Parent vs Child (Master Roles vs Derived Roles)
The Master and Derived Role methodology is a native inheritance framework within the SAP Profile Generator (PFCG). 
It serves as an alternative approach to the 3-Tier (Enabler) model. 
This design is highly effective for organizations with low-to-medium organizational variation across locations, 
as it structures roles through a parent-child template relationship.

**Master Role (The Parent/Template):** 
This role defines what a user can do. It houses the menus, Transaction Codes (T-codes), reports, Web Dynpros, and authorization objects. 
Crucially, organizational levels (such as Company Code, Plant, or Sales Organization) are left blank or unmaintained. Master roles must never be directly assigned to end-users.

**Derived Role (The Child/Instance):** 
This role inherits the exact functional layout (menus, T-codes, objects) from its designated Master role. 
The only components defined uniquely inside a Derived role are its explicit Organizational Levels. 
When a Master role is updated and pushed, it overwrites the authorizations of all child roles while preserving their unique location data.


## Critical Authorization Objects

```text
S_USER_AGR
S_USER_GRP
S_USER_PRO
S_RFC
S_TABU_DIS
S_TABU_NAM
S_DEVELOP
S_PROGRAM
S_TCODE
```


## Access Reviews

- Monthly
- Quarterly
- Annual

---

# Authentication Security

## Password Security

### Recommended Parameters

```text
login/min_password_lng
login/password_expiration_time
login/fails_to_user_lock
login/password_history_size
```

## Multi-Factor Authentication

- SAP GUI
- Fiori
- SAP Cloud Solutions

## Single Sign-On

- Kerberos
- SAML 2.0
- Microsoft Entra ID
- Identity Authentication Service (IAS)

## Certificate Management

- PKI Design
- Certificate Renewal
- Trust Configuration

---
# Risk Analysis

## Critical Actions
- [X] [Data Migration Tools (LSMW/LTMC/Migrate Your Data)](docs/Data-Migration-tool.md)


## Segregations of Duty


---
# SAP Basis Security

## System Hardening

- Secure Installation
- Remove Default Accounts
- Secure Services

## Security Parameters

```text
rdisp/gui_auto_logout
login/min_password_lng
auth/rfc_authority_check
```

## RFC Security

- Trusted RFC Review
- RFC User Restrictions
- Technical User Governance

## Gateway Security

### secinfo

### reginfo

### gw/acl_mode

## OS Security

- File Permissions
- Service Accounts
- Logging

## Database Security

- Privileged Access
- Encryption
- Audit Logging

---

# SAP HANA Security

## User Management

## Role Management

## Audit Policies

## Encryption

### Data at Rest

### Data in Transit

## Sensitive Data Protection

- Masking
- Anonymization

## Backup Security

- Encrypted Backups
- Access Controls

---

# SAP Fiori Security

## Fiori Architecture

## Catalog Security

## Group Security

## Space and Page Security

## OData Service Security

## Launchpad Hardening

## Fiori Access Reviews

---

# SAP BTP Security
## Guideline
SAP provides [SAP BTP Security Recommendations](https://help.sap.com/docs/btp/sap-btp-security-recommendations-c8a9bb59fe624f0981efa0eff2497d7d/sap-btp-security-recommendations) at 304 topics (as of 08/2026) to harden BTP . It can be mapped with Secure Operations Map as well.

## Global Account Security

## Subaccount Security

## Role Collections

## Identity Authentication Service (IAS)

## Identity Provisioning Service (IPS)

## Cloud Connector Security

## Secret Management

## Tenant Security

---

# SAP Cloud Application Security
- [X] Cloud-security-checklist.md

- [X] Security on SAP ECS (RISE)

## LogServ & RAVEN
<img width="1192" height="655" alt="image" src="https://github.com/user-attachments/assets/08e05d92-3806-4b6a-b1c3-a37fc23473f1" />

### LogServ
Referring to this [nice article by Jatin Tiwari](https://www.linkedin.com/posts/jatin-tiwari999_sap-logserv-sap-logserv-is-an-optional-share-7405256037907234817-EDwl/)
```text
SAP LogServ is an optional RISE with SAP / SAP Enterprise Cloud Services (ECS) offering that centralizes infrastructure, OS, database, and SAP layer logs and forwards them to your SIEM or log platform; enablement mainly revolves around contracting it, selecting log scope, and integrating with tools like Microsoft Sentinel or Splunk. 

What SAP LogServ ✔️  
SAP LogServ is an ECS service for collection, storage, forwarding, and access of logs from all SAP-managed systems in RISE with SAP (OS, DB, application, network, etc.).​
It is purchased as an additional managed service on top of RISE and is intended to restore the log visibility customers lose when SAP operates the infrastructure layer.​

```
SAP provided [LogServ introduction video](https://sapvideo.cfapps.eu10-004.hana.ondemand.com/?entry_id=1_4gufcxqa) (57m) as well 

How ECS Security Portal looks like:
<img width="1467" height="625" alt="image" src="https://github.com/user-attachments/assets/a27135f8-3f4b-449d-b859-781129850a0e" />

Sample log from LogServ in JSON:
<img width="1687" height="307" alt="image" src="https://github.com/user-attachments/assets/525221ca-e7a7-477a-b193-ea647f01a489" />

more information about [LogServe](https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-members/ultimate-blog-series-sap-logserv-integration-with-microsoft-sentinel/ba-p/14126401)

## RAVEN (Risk and Vulnerability Engine)

Sample Dashboard from RAVEN:
<img width="1681" height="586" alt="image" src="https://github.com/user-attachments/assets/507c127c-8992-4813-91e2-8c4f11f4827d" />
<img width="1680" height="835" alt="image" src="https://github.com/user-attachments/assets/fad5602a-f360-47b8-b6b3-d700e297a055" />
<img width="1689" height="802" alt="image" src="https://github.com/user-attachments/assets/0969b463-a875-45d2-8c43-148743125f1b" />
<img width="1693" height="767" alt="image" src="https://github.com/user-attachments/assets/313d4a91-c0f6-4a46-8e02-8845aa076ee0" />
<img width="1571" height="705" alt="image" src="https://github.com/user-attachments/assets/1affb659-7e20-41cc-a510-b4b4f1eafaa6" />

<sub>*Image Source: SAP Security Web Cast - LogServ&Raven Demo 20.08.2026*</sub>

## SAP SuccessFactors

- RBP Governance
- MFA
- Integration Security

## SAP Ariba

- User Access Reviews
- Supplier Access Governance

## SAP Concur

- Administrator Controls
- Audit Logging

## SAP Analytics Cloud

- Workspace Security
- Data Access Controls

## SAP Datasphere

- Data Access Governance
- Sharing Controls

---

# API and Integration Security

## SAP Integration Suite

## API Authentication

- OAuth2
- Mutual TLS
- Certificate Authentication

## API Security Best Practices

- Token Lifecycle Management
- Secrets Management
- Encryption Standards

## Secure Integrations

- SAP to SAP
- SAP to Non-SAP
- Third-Party Integrations

## API Monitoring

- Authentication Failures
- Abuse Detection
- Rate Limiting

---

# Monitoring and Threat Detection

## SAP Security Audit Log

## HANA Audit Log

## BTP Audit Log

## SIEM Integration

- Microsoft Sentinel
- Splunk
- QRadar

## Detection Use Cases

### Privilege Escalation

### Emergency Access Misuse

### Sensitive Table Access

### RFC Abuse

### Failed Login Attacks

### Suspicious Configuration Changes

---

# Vulnerability and Patch Management

Continuous review of system Vulnerability and Patch Management promotes ISO 27001 framework:
- Vulnerability management
- Patch management
- Secure operations


## Security Notes Management

### STEP 1: Discovery
The objective is to understand the current security posture, identify missing SAP Security Notes (patches), assess risks, and establish a remediation strategy before implementation.
The primary goals are:

- Identify all SAP systems in scope.
- Determine current patch levels.
- Discover missing SAP Security Notes.
- Identify vulnerable software components.
- Assess business and technical risks.
- Prioritize remediation activities.
- Build a Security Note remediation roadmap.

**Sources and Tools**
* 1. Monthly SAP Security Patch Day
* 2. Transaction code SNOTE
* 3. SOLUTION MANAGER: System Recommendations (sunset by end of 2027)
* 4. Cloud ALM: CSA SAP Note
   CALM CSA "Recommended Security Notes" is another SAP effort to replace SYSREC.
   <img width="1362" height="292" alt="image" src="https://github.com/user-attachments/assets/41eb1621-66ea-4cef-b576-28e0efdaa2f5" />
   At the time of writing this one (08/2026), this tool was just released with very simply UI.
   It shows only relevant notes that affect respective system, but unable to provide comment or change status like in SYSREC. <BR>
   <BR>
   Find more detail at [Calculate Security Notes](https://help.sap.com/docs/cloud-alm/applicationhelp/calculating-security-notes)<BR>
   <img width="450" height="222" alt="image" src="https://github.com/user-attachments/assets/fc616bea-f722-4f8b-9264-d546bfedbb9e" />
   >NOTE: <BR>
   >If you don't see **Calculate Security Notes** button, assure that you have authorization **Security Notes Viewer** assigned to your SID by CALM Admin.
    
* 5. SAP BAIP/BTP Application Vulnerability Report
Security Patch detection within SAP BTP is not included in SYSREC.
SAP develops an extra app called Application Vulnerability Report (AVR) for this purpose.

It scans BTP Subaccount and map with known CVE, then generate report.

<img width="446" height="225" alt="image" src="https://github.com/user-attachments/assets/abba349b-c265-4f60-8443-f827cbba6f1a" />
<img width="709" height="543" alt="image" src="https://github.com/user-attachments/assets/9145538b-6058-4561-bb1c-09a519227dfc" />
<img width="709" height="632" alt="image" src="https://github.com/user-attachments/assets/4f32d067-926d-4d99-923c-ac488b0b7aa5" />


SOURCE:
1.	[Application Vulnerability Report](https://influence.sap.com/sap/ino/#/idea/368050/?section=sectionDetails)
2.	[Introducing Application Vulnerability Report for CF](https://community.sap.com/t5/technology-blog-posts-by-sap/introducing-application-vulnerability-report-for-cloudfoundry-applications/ba-p/14281684)




###  STEP 2: Risk Assessment

###  STEP 3: Realization

###  STEP 4: Summary Report


## Patch Governance

- Monthly Review: Define KPI for each severity and criticality. Keep in mind that higher CVSS may not pose higher risk than lower CVSS. True criticality depends on your system configurations and asset sensitivity.
  Just use CVSS as guide, but never ignore low CVSS one.
- Monthly cycle: 
  1. Second Tuesday is Security patch day, but not limied to. SAP may publish emergency security patch anytime if it's a serious one.
  2. Follow through 3-step approach: DISCOVERY --> RISK ASSESSMENT --> REALIZATION --> SUMMARY REPORT

- Emergency Patch Process
  
Emergency Patch SLA Recommendation<BR>
<img width="600" height="210" alt="image" src="https://github.com/user-attachments/assets/62689254-2559-4302-a291-0cc96fa82d22" />



## Vulnerability Scanning Scope
- Infrastructure
- Operating System
- Database
- Applications

## Key Success Criteria
✅ Complete SAP landscape visibility<BR>
✅ 100% identification of missing Security Notes<BR>
✅ Risk-based prioritization rather than patch-count prioritization<BR>
✅ Alignment with ISO 27001, NIST CSF, DORA, and NIS2 requirements<BR>
✅ Executive-approved remediation plan<BR>

---

# Data Protection and Privacy

## Data Classification

- Public
- Internal
- Confidential
- Restricted

## Data Access Controls

## Encryption Requirements

## Data Retention

## GDPR Compliance

## Data Masking

## Test Data Protection

---

# AI Security for SAP

## AI Governance

## SAP Joule Security

## Prompt Security

## AI Data Protection

## AI Risk Management

## Third-Party AI Integration Security

## AI Compliance

- ISO 42001
- EU AI Act

---

# Compliance and Regulatory Mapping

## ISO 27001

### Access Control

### Logging

### Vulnerability Management

### Incident Management

## NIST Cybersecurity Framework

### Govern

### Identify

### Protect

### Detect

### Respond

### Recover

## NIS2

## DORA

## SOX

## GDPR

---

# Incident Response

## SAP Security Incident Process

### Preparation

### Detection

### Analysis

### Containment

### Eradication

### Recovery

### Lessons Learned

## Incident Playbooks

### Unauthorized Access

### Data Breach

### Privilege Escalation

### Malware

### Ransomware

### Insider Threat

---

# SAP Security Baselines

SAP Security Baseline is a defined set of minimum security requirements and configuration standards that every SAP system should meet to maintain an acceptable level of security. It serves as a foundation for protecting SAP landscapes against unauthorized access, misconfiguration, privilege abuse, cyber threats, and compliance violations.

The baseline typically covers key areas such as:

- User and authentication security
- Privileged access management
- Secure system configuration
- RFC and interface security
- Logging and audit trails
- Vulnerability and patch management
- Security monitoring and incident detection
- etc.

Recent version as of 09/2026: [SAP Security Baseline v2.6 (2025)](docs/Security_Baseline_Template_V2.6.pdf)

> HINT! <BR> Not everything in standard SAP Security Baseline is valid for your company
> It depends upon your local regulation and company requirements as well.<BR>
> For example, minimum Password length may be proposed at 12 characters,  
![alt text](docs/image/SAP_SBL_PasswordLength.png) 
> 
> If your company adheres with [CISA]("https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/require-strong-passwords"), your baseline turns to be 16. <BR>
![alt text](docs/image/CISA_PasswordLength.png) 
>

### Best Practice for Defining Your Own SAP Security Baseline
The most effective SAP Security Baseline is risk-based, measurable, continuously monitored, and aligned with business objectives, rather than a simple checklist copied from SAP recommendations.
**1. Start with a Control Framework, Not Technical Settings**

Avoid beginning with profile parameters or transaction codes.
Instead, define baseline domains that reflect security objectives:

|              Domain              |                  Objective                  |
|:---------------------------------|:--------------------------------------------|
| Identity & Authentication        | Ensure users are properly authenticated     |
| Privileged Access                | Control and monitor administrative access   |
| Authorization Management         | Enforce least privilege                     |
| Secure Configuration             | Prevent insecure system settings            |
| RFC & Interface Security         | Protect system-to-system communications     |
| Vulnerability & Patch Management | Reduce exposure to known vulnerabilities    |
| Logging & Monitoring             | Enable threat detection and investigation   |
| Data Protection                  | Protect sensitive business data             |
| Change & Transport Security      | Ensure controlled system changes            |
| Cloud & Hybrid Security          | Secure SAP BTP and cloud-connected services |


Think of the baseline as a [Security Control Catalog](docs/Control-Catalog.md), not a parameter catalog.


**2. Define Controls Using a Standard Template**

See sample at [Security Control Catalog](docs/Control-Catalog.md)

**3.Focus on Risks, Not Transactions**

Many organizations create baselines around Critical Transactions such as:
SU01
PFCG
SM59
SM19

This becomes difficult to maintain.
Instead define risks:

| Risk                | Example Controls     |
|---------------------|----------------------|
| Unauthorized Access | Password Policy, MFA |
| Privilege Abuse     | SAP_ALL Monitoring   |
| System Compromise   | Security Notes       |
| Data Exfiltration   | Download Monitoring  |
| Lateral Movement    | RFC Security         |
| Lack of Detection   | Audit Logging        |

This keeps the baseline relevant through SAP upgrades and migrations.


**4. Separate Baseline by SAP Technology**

A common mistake is creating a single baseline for everything.
Create specific baselines for:

- SAP ECC or S/4HANA
- SAP BW or SAC, BDC
- SAP Solution Manager, Focused Run, Cloud ALM
- SAP BTP (Business Technology Platform)
- SAP HANA Database
- SAP Fiori
- SAP Gateway
- SAP Integration Suite (CPI)
- SAP Joule
- SAP SaaS : SuccessFactor, Concur, Signavio, Ariba, etc.
- etc.

Each technology introduces different threats and controls.


### Benefits of SAP Security Baseline

**1. Reduces Security Risk**
- Identifies and eliminates insecure configurations.
- Reduces the likelihood of unauthorized access, data breaches, and privilege escalation.

**2. Establishes a Consistent Security Standard**
- Ensures all SAP systems are secured according to the same minimum requirements.
- Simplifies governance across complex SAP landscapes.

**3. Supports Regulatory Compliance**
- Helps demonstrate alignment with frameworks such as ISO 27001, NIST CSF, NIS2, DORA, SOX, and PCI-DSS.
- Provides auditable evidence of security controls.

**4. Enables Continuous Security Monitoring**<BR>
- Defines measurable controls that can be continuously monitored using tools such as SecurityBridge, SAP Focused Run, SIEM, or SAP GRC.
- Improves visibility into security posture over time.

**5. Improves Operational Efficiency**<BR>
- Standardizes security reviews and assessments.
- Allows security teams to focus on exceptions and high-risk findings rather than manual system-by-system validation.


---
# SAP Security Platform
- ✅ [SecurityBridge](https://securitybridge.com/)
- ✅ [Onapsis](https://onapsis.com/)
- ✅ [Layer7](https://www.layersevensecurity.com/)
- ✅ [Xiting](https://xiting.com/en/)
- ✅ [Pathlock CAC](https://pathlock.com/products/cybersecurity-application-controls/)
- ✅ [SAP Enterprise Threat Detection (ETD)](https://www.sap.com/products/financial-management/enterprise-threat-detection.html)
- ✅ [SAP Cloud ALM - CSA](https://support.sap.com/en/alm/sap-cloud-alm/operations/expert-portal/configuration-security-analysis/csa-content.html?isu_page=1)
- ✅ [DEMO - Create your own Dashboard](https://github.com/thanagit-thong/SAP-SECURITY/blob/main/DEMO_SAP_DASHBOARD/index.html)

## ADVANTAGE OF HAVING EXTRA PLATFORM  
Traditional cyber security tools are blind to the inner workings of an SAP ecosystem.
Standard security solutions (like generic Firewalls, Antivirus, or traditional SIEMs) monitor network traffic and operating systems but cannot read or interpret SAP-specific protocols (like RFC, DIAG), application logs, or ABAP code. Without a dedicated SAP security platform, your core business data sits in a massive security blind spot.

Here is a detailed breakdown of why these platforms are necessary to safeguard an SAP environment:

### 1. Eliminating the Security Blind Spot (Context-Aware Monitoring)
- **SAP Logs are Cryptic:** SAP generates massive volumes of proprietary logs. 
Traditional SIEMs cannot contextualize this data, leading to missed critical events or overwhelming "alert fatigue.
- **Log Enrichment:** Some platforms specialize in parsing, correlation, and translating complex SAP logs into actionable security insights that your main Security Operations Center (SOC) can actually understand.

### 2. Securing Custom Code (ABAP Security)
- **The Backdoor Risk:** Most enterprises write millions of lines of custom code (ABAP) to tailor SAP to their business.
Traditional application security scanners cannot analyze ABAP code for vulnerabilities.
- **DevSecOps Integration:** Tools like SecurityBridge and Layer Seven Security scan custom code during development and before it hits production, preventing developers from accidentally introducing vulnerabilities, data leaks, or malicious backdoors.

### 3. Real-Time Threat Detection & Behavioral Analysis
- **Insider Threats:** A large portion of SAP breaches involve internal users abusing high privileges or executing unauthorized data downloads.
- **Exploit Prevention:** These platforms look for anomalous behavior, such as sudden privilege escalation or unauthorized Remote Function Calls (RFC).
For unpatched systems, some platforms offer "virtual patching" to block known exploits at the network level until a permanent SAP Note can be applied.

### 4. Automated Vulnerability & Patch Management
- **Complexity of SAP Notes:** SAP releases security patches (SAP Security Notes) every month.
Manually reviewing, testing, and applying these across dozens of SAP landscapes is time-consuming.
- **Continuous Assessment:** These platforms automatically scan your entire SAP landscape for misconfigurations, default passwords, open ports, and missing patches, prioritizing them based on actual business risk.

### 5. Continuous Audit & Compliance (SOX, GDPR, NIS2)
- **Automated Evidence Collection:** Preparing for a financial or data privacy audit manually takes weeks of extracting tables and user lists.
- **Segregation of Duties (SoD):** These platforms continuously monitor compliance frameworks, ensuring that users do not have conflicting roles (e.g., the ability to both create a vendor and approve a payment) and flag unauthorized emergency access (Firefighter IDs) instantly.

## HOW TO KICKSTART
If you have budget constraint, or you are a lone wolf in SAP Security Operations, starting with [SAP Cloud ALM CSA (Configuration & Security Analysis)](https://support.sap.com/en/alm/sap-cloud-alm/operations.html?isu_page=1&anchorId=section_881666798) is a low hanging fruit without surprise invoice after you.
Cloud ALM is free (until certain level) with low configuration effort. 
Check out [Note 3499485](https://me.sap.com/notes/0003499485):
```text
-------------------------------------------
What is the cost of SAP Cloud ALM?
-------------------------------------------
  No license or subscription fee is required for SAP Cloud ALM. According to the usage rights, customers with 
SAP Cloud Service subscriptions containing Enterprise Support, cloud editions, with SAP Enterprise Support, 
or with Product Support for Large Enterprises are entitled to use one SAP Cloud ALM tenant per customer 
number free of charge. This includes a baseline of 24 GB SAP HANA Memory and a baseline of 24 GB 
monthly outbound API data transfer. 
```

Up until the demand from corporate cybersecurity and/or ITGC auditor is higher, 
.. or your SAP Security Operations team grow up, 
.. or you encounter with cybersecurity challenges which force you to go beyonds what Cloud ALM can serve.  
Then it's time to change your tool on hands to be anything more advance like SecurityBridge, Onapsis, Layer7, ETD, etc.

---
# SAP Penetration Test

SAP Penetration Testing (SAP Pentest) is a controlled security assessment that simulates real-world attacks against SAP systems to identify vulnerabilities before attackers can exploit them.

Unlike traditional infrastructure penetration testing that focuses on operating systems, databases, and networks, SAP pentesting targets SAP-specific components

> Simple question: <BR>
> "If an attacker gained access to the network or internet-facing SAP components, what could they do?"

# SAP Pentest Methodology

## Phase 1: Reconnaissance

Collect information about:

- SAP system landscape
- Hosts
- Open ports
- Available services

### Common SAP Ports

| Service | Port |
|----------|------|
| SAP Dispatcher | 32XX |
| SAP Gateway | 33XX |
| ICM HTTP | 80XX |
| ICM HTTPS | 443XX |
| Message Server | 36XX |
| SAProuter | 3299 |
| SAP HANA Database | 30015 |

### Key Questions

- Which SAP systems are exposed?
- Which SAP versions are running?
- Which services are reachable from the network?

---

## Phase 2: Vulnerability Identification

Review SAP-specific vulnerabilities and misconfigurations.

### Missing Security Patches

Check:

- SAP Security Notes
- HotNews Notes
- Kernel vulnerabilities

Typical findings:

- Remote Code Execution (RCE)
- Authentication bypass
- Information disclosure
- Privilege escalation

### Weak Configuration

#### Message Server ACL

Insecure example:

```text
ms/acl_info = *
ms/acl_file_int = *
ms/acl_file_ext = *
```

Risks:

- Unauthorized system registration
- Rogue application server registration
- Internal lateral movement
- Trust abuse

#### Gateway Security

Insecure example:

```text
gw/acl_mode = 0
sec_info = allow *
reg_info = allow *
```

Risks:

- RFC abuse
- External program registration
- Potential OS command execution
- Lateral movement between SAP systems

### Weak Authentication

Examples:

- Default passwords
- Shared technical users
- SAP_ALL assigned to service accounts
- Missing MFA for administrators

---

## Phase 3: Authorization Assessment

Many SAP compromises occur through excessive privileges rather than software vulnerabilities.

Typical attack path:

1. Compromise a user account
2. Escalate privileges
3. Access sensitive business functions
4. Maintain persistence

### Critical Authorization Objects

```text
S_USER_GRP
S_USER_AGR
S_USER_PRO
S_RFC
S_TABU_DIS
S_DEVELOP
S_DATASET
```

Review:

- Excessive privileges
- Segregation of Duties (SoD) conflicts
- Critical transaction access
- Sensitive table access

---

# SAP Technical Attack Areas

## 1. RFC Security Testing

Evaluate:

- Trusted RFC relationships
- Stored credentials
- RFC user permissions
- Cross-system trust configurations

### Common Finding

```text
RFC User = SAP_ALL
```

### Impact

Compromise of one SAP system may lead to compromise of connected systems.

---

## 2. Gateway Security Testing

Review:

### reg_info

Controls which external programs can register with the SAP Gateway.

### sec_info

Controls which systems and users may access registered programs.

### Risks

Misconfiguration may allow:

```text
SAP → External Program Abuse
SAP → Potential OS Command Execution
SAP → Unauthorized RFC Calls
```

---

## 3. Message Server Security Testing

Review:

```text
ms/acl_file_int
ms/acl_file_ext
ms/acl_info
```

Particularly dangerous configurations:

```text
ms/acl_file_int = *
ms/acl_file_ext = *
```

### Risks

- Rogue application server registration
- Information disclosure
- Service disruption
- Internal attack pivoting
- Trust boundary bypass

### Security Principle

> Firewalls protect the perimeter.  
> Message Server ACLs protect SAP trust relationships.

---

## 4. SAP Fiori Security Testing

### Authentication Review

- MFA implementation
- SSO configuration
- Session management
- Password policies

### Authorization Review

- OData service permissions
- Catalog assignments
- Role mappings
- Privilege escalation opportunities

### Web Security Review

- Cross-Site Scripting (XSS)
- Cross-Site Request Forgery (CSRF)
- Clickjacking
- Broken access control

---

## 5. SAP HANA Security Testing

Review:

- SYSTEM user usage
- Password policies
- Audit configuration
- Privilege assignments
- Database exposure

### Example Risk

Potential SQL injection exposure:

```sql
SELECT * FROM USR02
```

### Impact

- Unauthorized data access
- Credential disclosure
- Business data extraction
- Privilege escalation

---

# Common High-Risk Findings

## SAP_ALL Assigned to Technical Users

Examples:

```text
SAP_WFRT
RFC_USERS
PI_USERS
INTERFACE_USERS
```

### Risk

A compromised technical account becomes a full SAP administrator.

### Impact

- User administration
- Data access
- Configuration changes
- Remote execution capabilities

---

## Gateway ACL Disabled

Configuration:

```text
gw/acl_mode = 0
```

### Risk

- Unauthorized external program registration
- RFC abuse
- Expanded attack surface

---

## Critical SAP Security Notes Missing

Common in legacy environments.

### Potential Impact

- Remote Code Execution
- Authentication bypass
- Privilege escalation
- Information disclosure

---

## Trusted RFC Without Restriction

Attack example:

```text
Compromise DEV
    ↓
Compromise QA
    ↓
Compromise PRD
```

### Risk

Trust relationships may allow attackers to move between systems without additional authentication.

---

## Message Server ACL Misconfiguration

Configuration:

```text
ms/acl_file_int = *
ms/acl_file_ext = *
```

### Risk

- Unauthorized server registration
- Unauthorized communication
- Trust exploitation
- Lateral movement within SAP landscape

---

## Excessive Critical Authorizations

Examples:

```text
S_RFC
S_DEVELOP
S_TABU_DIS
S_USER_PRO
```

### Risk

Attackers may gain:

- Sensitive table access
- User administration rights
- Program execution privileges
- Development access

---

# Typical Tools Used

## SAP-Specific Security Tools

### SAP Security Optimization Service (SOS)

Used for:

- Security configuration review
- SAP Note compliance assessment
- Security posture evaluation

### SAP EarlyWatch Alert (sunset end of 2027)

Used for:

- Landscape health checks
- System recommendations
- Operational security observations

### SAP Code Vulnerability Analyzer

Used for:

- ABAP source code scanning
- Secure coding assessment
- Vulnerability detection


---

## Commercial SAP Security Platforms

You may use capabilities from commercial platform such as Onapsis, SecurityBridge, Pathlock Suite, etc. to accelerate pentest process.
Check out [SAP Security Platform](#sap-security-platform)

---

## Infrastructure & Network Testing Tools

### Nmap

Used for:

- Port scanning
- Service discovery
- Version detection

### Nessus

Used for:

- Vulnerability scanning
- Configuration assessment
- Patch verification

### Wireshark

Used for:

- Network traffic analysis
- SAP protocol inspection
- Troubleshooting

---

## Application Security Testing Tools

### Burp Suite

Used for:

- Fiori testing
- Web application assessments
- Authentication testing
- API security testing

### OWASP ZAP

Used for:

- Web vulnerability identification
- Automated scanning
- Security testing of SAP web interfaces

---

## Authorized Exploitation Frameworks

### Metasploit

Used where permitted for:

- Validation of vulnerabilities
- Controlled exploitation
- Attack path verification

> Note: Exploitation should only be performed with explicit approval and within the agreed pentest scope.

## Playbook
Recommended Pentest Playbook: [https://github.com/SecuritySilverbacks/sap-pentest-playbook](https://github.com/SecuritySilverbacks/sap-pentest-playbook)


---
# SAP Security Community and Knowledge Sources
- ✅ [SAP Insider](https://copenhagen.sapinsider.org/)
- ✅ [SAP Security Forum](https://pages.community.sap.com/topics/security)
- ✅ Recommended articles:
  - [SAP Security Awareness: The Control You Can’t Configure](https://www.linkedin.com/pulse/sap-security-awareness-control-you-cant-configure-peter-doyle-tnnle/)
  - [SAP Security: The Foundation of Secure and Compliant SAP Landscapes](https://www.linkedin.com/pulse/sap-security-foundation-secure-compliant-landscapes-sonawane-hc17f/)
  - [Beyond Compliance: SAP Security as Strategic Advantage](https://www.linkedin.com/pulse/beyond-compliance-sap-security-strategic-advantage-jarod-sandham-9fsue/)
  - [Why I’m Writing About SAP Security (and What I’ll Focus On)](https://www.linkedin.com/pulse/why-im-writing-sap-security-what-ill-focus-peter-doyle-46kpe/)
  - [Hardening SAP: The 10 Most Common Misconfigurations (and How to Fix Them)](https://www.linkedin.com/pulse/hardening-sap-10-most-common-misconfigurations-how-fix-peter-doyle-ympue/)
    
---
# Checklists and Templates

## Security Review Checklist

## Go-Live Security Checklist

## System Hardening Checklist

## Role Design Checklist

## Access Review Checklist

## Firefighter Access Checklist

## Vulnerability Assessment Template

## Risk Assessment Template

## Security Exception Template

---

# Quick Reference Library
- [x] [Note 2191612_: Use of Security Audit Log as of NetWeaver 7.50](https://me.sap.com/notes/2191612)

## Critical Transactions

```text
SU01
SU24
SU25
PFCG
SM19
SM20
SM59
SCC4
SE16N
SE38
SA38
RSAU_CONFIG
RZ10
RZ11
STMS
DBACOCKPIT
```

## Critical Tables

```text
USR02
USR04
AGR_USERS
AGR_1251
UST04
UST12
RFCDES
TSTCA
USRACL
```

## Critical Authorization Objects

```text
S_TCODE
S_RFC
S_TABU_DIS
S_TABU_NAM
S_USER_GRP
S_USER_AGR
S_USER_PRO
S_DEVELOP
S_PROGRAM
S_DATASET
```

## Useful SAP Security Reports

```text
RSUSR003
RSUSR008_009_NEW
RSUSR200
RSUSR070
RSPFPAR
```

---

# Contributing

## Contribution Guidelines

- Follow repository standards
- Use references where possible
- Update changelog
- Submit pull request

## Review Process

1. Submit Pull Request
2. Technical Review
3. Security Validation
4. Approval
5. Publish

---

# Disclaimer

> This repository is provided for educational and informational purposes only.
> All content is provided "AS IS" without warranty of any kind.
> Users are responsible for validating recommendations in their own SAP environments.
> Contributors and maintainers shall not be held liable for any direct or indirect damages resulting from the use of this content.
