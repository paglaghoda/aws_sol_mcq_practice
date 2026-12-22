# Appendix: Security, networking, billing and support

35 questions. Click **Show answer** to check yourself.

## Easy

### CLF-A001 · direct · Security and IAM

Which AWS service records the API calls made in an AWS account, including who made them and when?

- **A.** Amazon Inspector
- **B.** AWS Config
- **C.** Amazon CloudWatch
- **D.** AWS CloudTrail

<details><summary>Show answer</summary>

**Answer: D**

CloudTrail logs account activity and API calls for auditing.

</details>

### CLF-A002 · direct · Security and IAM

Where can customers download AWS compliance reports such as SOC and ISO certifications?

- **A.** AWS Config
- **B.** Amazon Macie
- **C.** AWS Trusted Advisor
- **D.** AWS Artifact

<details><summary>Show answer</summary>

**Answer: D**

AWS Artifact provides on-demand access to AWS's compliance reports and agreements.

</details>

### CLF-A014 · direct · Networking, databases and monitoring

Which AWS service lets you launch AWS resources in a logically isolated virtual network that you define?

- **A.** AWS Direct Connect
- **B.** Amazon VPC
- **C.** Amazon CloudFront
- **D.** Amazon Route 53

<details><summary>Show answer</summary>

**Answer: B**

Amazon Virtual Private Cloud provides an isolated network with your own subnets and routing.

</details>

### CLF-A015 · direct · Networking, databases and monitoring

Which AWS service is a managed relational database service that supports engines such as MySQL and PostgreSQL?

- **A.** Amazon RDS
- **B.** Amazon Redshift
- **C.** Amazon DynamoDB
- **D.** Amazon ElastiCache

<details><summary>Show answer</summary>

**Answer: A**

RDS runs managed relational databases. AWS handles patching, backups and more.

</details>

### CLF-A025 · direct · Billing, pricing and support

Which AWS tool estimates the cost of an architecture BEFORE it is deployed?

- **A.** AWS Cost and Usage Report
- **B.** AWS Budgets
- **C.** AWS Pricing Calculator
- **D.** AWS Cost Explorer

<details><summary>Show answer</summary>

**Answer: C**

Pricing Calculator models the cost of resources you plan to use.

</details>

### CLF-A026 · direct · Billing, pricing and support

Which statement about AWS data transfer pricing is generally TRUE?

- **A.** Data transfer out to the internet is always free
- **B.** Data transfer in is charged per GB at the highest rate
- **C.** Data transfer into AWS from the internet is free
- **D.** All data transfer is free within the Free Tier forever

<details><summary>Show answer</summary>

**Answer: C**

Inbound data transfer is free; outbound transfer to the internet is charged.

</details>

## Medium

### CLF-A003 · scenario · Security and IAM

An application running on an EC2 instance needs to read objects from an S3 bucket. What is the MOST secure way to grant access?

- **A.** Store an IAM user's access keys on the instance
- **B.** Make the bucket public
- **C.** Use the root user's access keys
- **D.** Attach an IAM role to the EC2 instance

<details><summary>Show answer</summary>

**Answer: D**

IAM roles give temporary, automatically rotated credentials, so no keys are stored on the instance.

</details>

### CLF-A004 · direct · Security and IAM

Which AWS service helps protect web applications from common attacks such as SQL injection and cross-site scripting?

- **A.** AWS Artifact
- **B.** Amazon GuardDuty
- **C.** AWS Shield Standard
- **D.** AWS WAF

<details><summary>Show answer</summary>

**Answer: D**

AWS WAF filters HTTP(S) requests using rules that block attacks such as SQL injection.

</details>

### CLF-A005 · direct · Security and IAM

Which IAM best practices should be followed for the AWS account root user? (Select TWO.)

- **A.** Share the root credentials with administrators
- **B.** Enable multi-factor authentication (MFA)
- **C.** Create access keys for the root user for automation
- **D.** Avoid using the root user for everyday tasks
- **E.** Use the root user for all deployments

<details><summary>Show answer</summary>

**Answer: B, D**

Protect root with MFA and use it only for the few tasks that require it.

</details>

### CLF-A016 · scenario · Networking, databases and monitoring

A company needs a fully managed, serverless NoSQL key-value database with single-digit millisecond performance at any scale. Which service should it use?

- **A.** Amazon Redshift
- **B.** Amazon Neptune
- **C.** Amazon RDS
- **D.** Amazon DynamoDB

<details><summary>Show answer</summary>

**Answer: D**

DynamoDB is AWS's serverless NoSQL key-value and document database.

</details>

### CLF-A017 · scenario · Networking, databases and monitoring

A company wants to receive an alert when an EC2 instance's CPU utilisation goes above 80% for 5 minutes. Which service should it use?

- **A.** AWS Config
- **B.** AWS Artifact
- **C.** Amazon CloudWatch alarms
- **D.** AWS CloudTrail

<details><summary>Show answer</summary>

**Answer: C**

CloudWatch collects metrics and triggers alarms on thresholds.

</details>

### CLF-A018 · direct · Networking, databases and monitoring

Which services help connect an on-premises data centre to AWS? (Select TWO.)

- **A.** Amazon CloudFront
- **B.** Amazon S3 Glacier
- **C.** AWS Artifact
- **D.** AWS Site-to-Site VPN
- **E.** AWS Direct Connect

<details><summary>Show answer</summary>

**Answer: D, E**

Direct Connect is a dedicated private connection; Site-to-Site VPN is an encrypted tunnel over the internet.

</details>

### CLF-A027 · scenario · Billing, pricing and support

A company wants to receive an email when its monthly AWS spend is forecast to exceed $500. Which service should it use?

- **A.** AWS Pricing Calculator
- **B.** AWS Budgets
- **C.** AWS Artifact
- **D.** AWS Trusted Advisor

<details><summary>Show answer</summary>

**Answer: B**

AWS Budgets sends alerts based on actual or forecast cost and usage.

</details>

### CLF-A028 · scenario · Billing, pricing and support

A finance team wants to visualise the last 12 months of AWS spending by service and forecast next month's costs. Which tool should it use?

- **A.** AWS Cost Explorer
- **B.** AWS Pricing Calculator
- **C.** AWS Artifact
- **D.** AWS Budgets only

<details><summary>Show answer</summary>

**Answer: A**

Cost Explorer analyses historical spending and provides forecasts.

</details>

### CLF-A029 · direct · Billing, pricing and support

Which benefits does consolidated billing in AWS Organizations provide? (Select TWO.)

- **A.** One bill for multiple AWS accounts
- **B.** Automatic encryption of all resources
- **C.** Combined usage across accounts for volume pricing discounts
- **D.** Free AWS Support for all accounts
- **E.** Unlimited Free Tier usage

<details><summary>Show answer</summary>

**Answer: A, C**

Consolidated billing gives a single bill and aggregates usage to reach volume discount tiers.

</details>

## Medium hard

### CLF-A006 · scenario · Security and IAM

A company wants a service that continuously analyses CloudTrail, VPC Flow Logs and DNS logs to detect malicious activity and compromised instances. Which service should it use?

- **A.** AWS Config
- **B.** Amazon Inspector
- **C.** Amazon GuardDuty
- **D.** AWS Artifact

<details><summary>Show answer</summary>

**Answer: C**

GuardDuty is an intelligent threat detection service that analyses these log sources.

</details>

### CLF-A007 · scenario · Security and IAM

A company needs to automatically discover personally identifiable information (PII) stored in its Amazon S3 buckets. Which service should it use?

- **A.** Amazon Inspector
- **B.** AWS Shield
- **C.** Amazon Macie
- **D.** Amazon GuardDuty

<details><summary>Show answer</summary>

**Answer: C**

Macie uses machine learning to discover and protect sensitive data such as PII in S3.

</details>

### CLF-A008 · direct · Security and IAM

Which tasks can ONLY be performed by the AWS account root user? (Select TWO.)

- **A.** Change the AWS Support plan
- **B.** Create an IAM user
- **C.** Launch an EC2 instance
- **D.** Close the AWS account
- **E.** Create an S3 bucket

<details><summary>Show answer</summary>

**Answer: A, D**

Only root can close the account or change the support plan (and a few other account settings). IAM users with permissions can do the rest.

</details>

### CLF-A009 · tricky · Security and IAM

Which statement about service control policies (SCPs) in AWS Organizations is TRUE?

- **A.** SCPs apply only to S3 buckets
- **B.** SCPs grant permissions to IAM users
- **C.** SCPs set the maximum permissions for member accounts but do not grant permissions
- **D.** SCPs replace IAM policies

<details><summary>Show answer</summary>

**Answer: C**

SCPs are guardrails. IAM policies inside the account must still grant the permissions.

</details>

### CLF-A019 · tricky · Networking, databases and monitoring

Which statement correctly compares security groups and network ACLs?

- **A.** Security groups are stateful and work at the instance level; network ACLs are stateless and work at the subnet level
- **B.** Both support only allow rules
- **C.** Network ACLs work at the instance level
- **D.** Security groups are stateless; network ACLs are stateful

<details><summary>Show answer</summary>

**Answer: A**

Security groups (instance, stateful, allow only) vs network ACLs (subnet, stateless, allow and deny).

</details>

### CLF-A020 · scenario · Networking, databases and monitoring

A company wants to run complex analytical queries on petabytes of historical sales data. Which AWS service is designed for this?

- **A.** Amazon ElastiCache
- **B.** Amazon RDS for MySQL
- **C.** Amazon Redshift
- **D.** Amazon DynamoDB

<details><summary>Show answer</summary>

**Answer: C**

Redshift is a data warehouse for large-scale analytics (OLAP). RDS and DynamoDB serve transactional workloads.

</details>

### CLF-A021 · scenario · Networking, databases and monitoring

A company wants to define its entire AWS infrastructure in template files so it can be deployed repeatedly and consistently. Which service should it use?

- **A.** AWS Systems Manager Session Manager
- **B.** Amazon CloudWatch
- **C.** AWS CloudFormation
- **D.** AWS Trusted Advisor

<details><summary>Show answer</summary>

**Answer: C**

CloudFormation provisions infrastructure from templates (infrastructure as code).

</details>

### CLF-A030 · tricky · Billing, pricing and support

On the CLF-C02 exam, which AWS Support plan is the LEAST expensive option that provides 24/7 phone, chat and email access to Cloud Support Engineers?

- **A.** Developer
- **B.** Basic
- **C.** Enterprise
- **D.** Business

<details><summary>Show answer</summary>

**Answer: D**

In the exam's plan list, Business is the lowest plan with 24/7 phone and chat. (AWS is replacing Developer and Business with Business Support+ from January 2027.)

</details>

### CLF-A031 · tricky · Billing, pricing and support

On the CLF-C02 exam, which AWS Support plan includes a designated Technical Account Manager (TAM)?

- **A.** Business
- **B.** Enterprise
- **C.** Developer
- **D.** Enterprise On-Ramp

<details><summary>Show answer</summary>

**Answer: B**

Enterprise includes a designated TAM. Enterprise On-Ramp provides a pool of TAMs.

</details>

### CLF-A032 · scenario · Billing, pricing and support

A company wants to split its AWS bill by department and project. What should it use?

- **A.** Cost allocation tags
- **B.** Service control policies
- **C.** AWS Artifact
- **D.** Security groups

<details><summary>Show answer</summary>

**Answer: A**

Tags on resources, activated as cost allocation tags, let Cost Explorer and reports break down costs.

</details>

## Hard

### CLF-A010 · tricky · Security and IAM

A company needs to track configuration changes to its AWS resources over time and check whether they comply with internal rules. Which service should it use?

- **A.** Amazon CloudWatch
- **B.** AWS Config
- **C.** AWS Trusted Advisor
- **D.** AWS CloudTrail

<details><summary>Show answer</summary>

**Answer: B**

Config records resource configuration history and evaluates it against rules. CloudTrail records API calls, CloudWatch records metrics.

</details>

### CLF-A011 · scenario · Security and IAM

A company needs DDoS protection with access to a 24/7 AWS response team and cost protection against scaling charges caused by an attack. Which service should it choose?

- **A.** AWS WAF only
- **B.** AWS Shield Advanced
- **C.** AWS Shield Standard
- **D.** Amazon GuardDuty

<details><summary>Show answer</summary>

**Answer: B**

Shield Standard is free basic protection. Shield Advanced adds the response team and DDoS cost protection.

</details>

### CLF-A012 · scenario · Security and IAM

A security team wants to scan EC2 instances and container images automatically for software vulnerabilities and unintended network exposure. Which service fits?

- **A.** Amazon Macie
- **B.** Amazon Inspector
- **C.** AWS Shield
- **D.** AWS Artifact

<details><summary>Show answer</summary>

**Answer: B**

Inspector continuously scans EC2, ECR images and Lambda for vulnerabilities and network exposure.

</details>

### CLF-A013 · direct · Security and IAM

Which TWO services help manage secrets and encryption keys? (Select TWO.)

- **A.** AWS Key Management Service (AWS KMS)
- **B.** AWS Artifact
- **C.** Amazon Inspector
- **D.** Amazon CloudFront
- **E.** AWS Secrets Manager

<details><summary>Show answer</summary>

**Answer: A, E**

KMS creates and manages encryption keys. Secrets Manager stores and rotates secrets such as database passwords.

</details>

### CLF-A022 · tricky · Networking, databases and monitoring

A company needs a private, dedicated network connection from its data centre to AWS and also wants traffic encrypted. Which statement is TRUE?

- **A.** Direct Connect is private but not encrypted by default; a VPN can be added to encrypt traffic
- **B.** CloudFront provides a private line to on-premises
- **C.** Site-to-Site VPN uses a dedicated private line
- **D.** Direct Connect always encrypts traffic automatically

<details><summary>Show answer</summary>

**Answer: A**

Direct Connect gives a dedicated private connection without encryption by default. Pairing it with a VPN (or MACsec) adds encryption.

</details>

### CLF-A023 · scenario · Networking, databases and monitoring

A company wants recommendations about idle resources, security groups with unrestricted access, and service limits that are close to being reached. Which service provides these checks?

- **A.** AWS Trusted Advisor
- **B.** AWS CloudTrail
- **C.** Amazon Inspector
- **D.** AWS Artifact

<details><summary>Show answer</summary>

**Answer: A**

Trusted Advisor inspects the account and recommends improvements for cost, security, performance, fault tolerance and service limits.

</details>

### CLF-A024 · direct · Networking, databases and monitoring

Which TWO services improve read performance or global delivery for an application? (Select TWO.)

- **A.** Amazon CloudFront
- **B.** AWS Artifact
- **C.** AWS Config
- **D.** Amazon ElastiCache
- **E.** AWS Budgets

<details><summary>Show answer</summary>

**Answer: A, D**

ElastiCache caches data in memory, and CloudFront caches content at edge locations close to users.

</details>

### CLF-A033 · tricky · Billing, pricing and support

Which tool provides the MOST detailed, line-item data about AWS costs and usage, suitable for loading into analytics tools?

- **A.** AWS Budgets
- **B.** AWS Pricing Calculator
- **C.** AWS Trusted Advisor
- **D.** AWS Cost and Usage Report

<details><summary>Show answer</summary>

**Answer: D**

The Cost and Usage Report (CUR) is the most granular billing dataset, delivered to S3.

</details>

### CLF-A034 · scenario · Billing, pricing and support

A company on the Basic Support plan wants access to the full set of AWS Trusted Advisor checks. What must it do, according to the exam?

- **A.** Buy Reserved Instances
- **B.** Upgrade to the Business Support plan or higher
- **C.** Nothing; Basic includes all checks
- **D.** Enable AWS Config

<details><summary>Show answer</summary>

**Answer: B**

Basic includes only core checks. The full set of Trusted Advisor checks needs Business (now Business Support+) or higher.

</details>

### CLF-A035 · calculation · Billing, pricing and support

A company runs one EC2 instance at $0.20 per hour for 10 hours a day on 22 working days a month, instead of 24/7 for 30 days. Approximately how much does it save each month by turning the instance off outside working hours?

- **A.** $44
- **B.** $144
- **C.** $56
- **D.** $100

<details><summary>Show answer</summary>

**Answer: D**

24/7 cost = 720 h × $0.20 = $144. Working-hours cost = 220 h × $0.20 = $44. Saving = $144 − $44 = $100.

</details>
