from qlib import Q, chapter, session
chapter("A")

# ---------- E1: security, IAM and security services  (session id 12)
session(12)
Q("E","direct","Which AWS service records the API calls made in an AWS account, including who made them and when?",
 ["AWS CloudTrail","Amazon CloudWatch","AWS Config","Amazon Inspector"],
 "CloudTrail logs account activity and API calls for auditing.")
Q("E","direct","Where can customers download AWS compliance reports such as SOC and ISO certifications?",
 ["AWS Artifact","AWS Trusted Advisor","AWS Config","Amazon Macie"],
 "AWS Artifact provides on-demand access to AWS's compliance reports and agreements.")
Q("M","scenario","An application running on an EC2 instance needs to read objects from an S3 bucket. What is the MOST secure way to grant access?",
 ["Attach an IAM role to the EC2 instance","Store an IAM user's access keys on the instance","Make the bucket public","Use the root user's access keys"],
 "IAM roles give temporary, automatically rotated credentials, so no keys are stored on the instance.")
Q("M","direct","Which AWS service helps protect web applications from common attacks such as SQL injection and cross-site scripting?",
 ["AWS WAF","AWS Shield Standard","Amazon GuardDuty","AWS Artifact"],
 "AWS WAF filters HTTP(S) requests using rules that block attacks such as SQL injection.")
Q("M","direct","Which IAM best practices should be followed for the AWS account root user? (Select TWO.)",
 ["Enable multi-factor authentication (MFA)","Avoid using the root user for everyday tasks","Share the root credentials with administrators","Create access keys for the root user for automation","Use the root user for all deployments"],
 "Protect root with MFA and use it only for the few tasks that require it.", k=2)
Q("MH","scenario","A company wants a service that continuously analyses CloudTrail, VPC Flow Logs and DNS logs to detect malicious activity and compromised instances. Which service should it use?",
 ["Amazon GuardDuty","Amazon Inspector","AWS Artifact","AWS Config"],
 "GuardDuty is an intelligent threat detection service that analyses these log sources.")
Q("MH","scenario","A company needs to automatically discover personally identifiable information (PII) stored in its Amazon S3 buckets. Which service should it use?",
 ["Amazon Macie","Amazon GuardDuty","AWS Shield","Amazon Inspector"],
 "Macie uses machine learning to discover and protect sensitive data such as PII in S3.")
Q("MH","direct","Which tasks can ONLY be performed by the AWS account root user? (Select TWO.)",
 ["Close the AWS account","Change the AWS Support plan","Create an IAM user","Launch an EC2 instance","Create an S3 bucket"],
 "Only root can close the account or change the support plan (and a few other account settings). IAM users with permissions can do the rest.", k=2)
Q("MH","tricky","Which statement about service control policies (SCPs) in AWS Organizations is TRUE?",
 ["SCPs set the maximum permissions for member accounts but do not grant permissions","SCPs grant permissions to IAM users","SCPs replace IAM policies","SCPs apply only to S3 buckets"],
 "SCPs are guardrails. IAM policies inside the account must still grant the permissions.")
Q("H","tricky","A company needs to track configuration changes to its AWS resources over time and check whether they comply with internal rules. Which service should it use?",
 ["AWS Config","AWS CloudTrail","Amazon CloudWatch","AWS Trusted Advisor"],
 "Config records resource configuration history and evaluates it against rules. CloudTrail records API calls, CloudWatch records metrics.")
Q("H","scenario","A company needs DDoS protection with access to a 24/7 AWS response team and cost protection against scaling charges caused by an attack. Which service should it choose?",
 ["AWS Shield Advanced","AWS Shield Standard","AWS WAF only","Amazon GuardDuty"],
 "Shield Standard is free basic protection. Shield Advanced adds the response team and DDoS cost protection.")
Q("H","scenario","A security team wants to scan EC2 instances and container images automatically for software vulnerabilities and unintended network exposure. Which service fits?",
 ["Amazon Inspector","Amazon Macie","AWS Artifact","AWS Shield"],
 "Inspector continuously scans EC2, ECR images and Lambda for vulnerabilities and network exposure.")
Q("H","direct","Which TWO services help manage secrets and encryption keys? (Select TWO.)",
 ["AWS Key Management Service (AWS KMS)","AWS Secrets Manager","Amazon Inspector","AWS Artifact","Amazon CloudFront"],
 "KMS creates and manages encryption keys. Secrets Manager stores and rotates secrets such as database passwords.", k=2)

# ---------- E2: networking, databases and monitoring  (session id 13)
session(13)
Q("E","direct","Which AWS service lets you launch AWS resources in a logically isolated virtual network that you define?",
 ["Amazon VPC","Amazon Route 53","Amazon CloudFront","AWS Direct Connect"],
 "Amazon Virtual Private Cloud provides an isolated network with your own subnets and routing.")
Q("E","direct","Which AWS service is a managed relational database service that supports engines such as MySQL and PostgreSQL?",
 ["Amazon RDS","Amazon DynamoDB","Amazon Redshift","Amazon ElastiCache"],
 "RDS runs managed relational databases. AWS handles patching, backups and more.")
Q("M","scenario","A company needs a fully managed, serverless NoSQL key-value database with single-digit millisecond performance at any scale. Which service should it use?",
 ["Amazon DynamoDB","Amazon RDS","Amazon Redshift","Amazon Neptune"],
 "DynamoDB is AWS's serverless NoSQL key-value and document database.")
Q("M","scenario","A company wants to receive an alert when an EC2 instance's CPU utilisation goes above 80% for 5 minutes. Which service should it use?",
 ["Amazon CloudWatch alarms","AWS CloudTrail","AWS Artifact","AWS Config"],
 "CloudWatch collects metrics and triggers alarms on thresholds.")
Q("M","direct","Which services help connect an on-premises data centre to AWS? (Select TWO.)",
 ["AWS Direct Connect","AWS Site-to-Site VPN","Amazon CloudFront","Amazon S3 Glacier","AWS Artifact"],
 "Direct Connect is a dedicated private connection; Site-to-Site VPN is an encrypted tunnel over the internet.", k=2)
Q("MH","tricky","Which statement correctly compares security groups and network ACLs?",
 ["Security groups are stateful and work at the instance level; network ACLs are stateless and work at the subnet level","Security groups are stateless; network ACLs are stateful","Both support only allow rules","Network ACLs work at the instance level"],
 "Security groups (instance, stateful, allow only) vs network ACLs (subnet, stateless, allow and deny).")
Q("MH","scenario","A company wants to run complex analytical queries on petabytes of historical sales data. Which AWS service is designed for this?",
 ["Amazon Redshift","Amazon RDS for MySQL","Amazon DynamoDB","Amazon ElastiCache"],
 "Redshift is a data warehouse for large-scale analytics (OLAP). RDS and DynamoDB serve transactional workloads.")
Q("MH","scenario","A company wants to define its entire AWS infrastructure in template files so it can be deployed repeatedly and consistently. Which service should it use?",
 ["AWS CloudFormation","AWS Trusted Advisor","AWS Systems Manager Session Manager","Amazon CloudWatch"],
 "CloudFormation provisions infrastructure from templates (infrastructure as code).")
Q("H","tricky","A company needs a private, dedicated network connection from its data centre to AWS and also wants traffic encrypted. Which statement is TRUE?",
 ["Direct Connect is private but not encrypted by default; a VPN can be added to encrypt traffic","Direct Connect always encrypts traffic automatically","Site-to-Site VPN uses a dedicated private line","CloudFront provides a private line to on-premises"],
 "Direct Connect gives a dedicated private connection without encryption by default. Pairing it with a VPN (or MACsec) adds encryption.")
Q("H","scenario","A company wants recommendations about idle resources, security groups with unrestricted access, and service limits that are close to being reached. Which service provides these checks?",
 ["AWS Trusted Advisor","AWS CloudTrail","Amazon Inspector","AWS Artifact"],
 "Trusted Advisor inspects the account and recommends improvements for cost, security, performance, fault tolerance and service limits.")
Q("H","direct","Which TWO services improve read performance or global delivery for an application? (Select TWO.)",
 ["Amazon ElastiCache","Amazon CloudFront","AWS Artifact","AWS Config","AWS Budgets"],
 "ElastiCache caches data in memory, and CloudFront caches content at edge locations close to users.", k=2)

# ---------- E3: billing, pricing and support  (session id 14)
session(14)
Q("E","direct","Which AWS tool estimates the cost of an architecture BEFORE it is deployed?",
 ["AWS Pricing Calculator","AWS Cost Explorer","AWS Budgets","AWS Cost and Usage Report"],
 "Pricing Calculator models the cost of resources you plan to use.")
Q("E","direct","Which statement about AWS data transfer pricing is generally TRUE?",
 ["Data transfer into AWS from the internet is free","Data transfer out to the internet is always free","All data transfer is free within the Free Tier forever","Data transfer in is charged per GB at the highest rate"],
 "Inbound data transfer is free; outbound transfer to the internet is charged.")
Q("M","scenario","A company wants to receive an email when its monthly AWS spend is forecast to exceed $500. Which service should it use?",
 ["AWS Budgets","AWS Pricing Calculator","AWS Artifact","AWS Trusted Advisor"],
 "AWS Budgets sends alerts based on actual or forecast cost and usage.")
Q("M","scenario","A finance team wants to visualise the last 12 months of AWS spending by service and forecast next month's costs. Which tool should it use?",
 ["AWS Cost Explorer","AWS Pricing Calculator","AWS Budgets only","AWS Artifact"],
 "Cost Explorer analyses historical spending and provides forecasts.")
Q("M","direct","Which benefits does consolidated billing in AWS Organizations provide? (Select TWO.)",
 ["One bill for multiple AWS accounts","Combined usage across accounts for volume pricing discounts","Free AWS Support for all accounts","Automatic encryption of all resources","Unlimited Free Tier usage"],
 "Consolidated billing gives a single bill and aggregates usage to reach volume discount tiers.", k=2)
Q("MH","tricky","On the CLF-C02 exam, which AWS Support plan is the LEAST expensive option that provides 24/7 phone, chat and email access to Cloud Support Engineers?",
 ["Business","Developer","Basic","Enterprise"],
 "In the exam's plan list, Business is the lowest plan with 24/7 phone and chat. (AWS is replacing Developer and Business with Business Support+ from January 2027.)")
Q("MH","tricky","On the CLF-C02 exam, which AWS Support plan includes a designated Technical Account Manager (TAM)?",
 ["Enterprise","Enterprise On-Ramp","Business","Developer"],
 "Enterprise includes a designated TAM. Enterprise On-Ramp provides a pool of TAMs.")
Q("MH","scenario","A company wants to split its AWS bill by department and project. What should it use?",
 ["Cost allocation tags","Security groups","AWS Artifact","Service control policies"],
 "Tags on resources, activated as cost allocation tags, let Cost Explorer and reports break down costs.")
Q("H","tricky","Which tool provides the MOST detailed, line-item data about AWS costs and usage, suitable for loading into analytics tools?",
 ["AWS Cost and Usage Report","AWS Budgets","AWS Pricing Calculator","AWS Trusted Advisor"],
 "The Cost and Usage Report (CUR) is the most granular billing dataset, delivered to S3.")
Q("H","scenario","A company on the Basic Support plan wants access to the full set of AWS Trusted Advisor checks. What must it do, according to the exam?",
 ["Upgrade to the Business Support plan or higher","Enable AWS Config","Buy Reserved Instances","Nothing; Basic includes all checks"],
 "Basic includes only core checks. The full set of Trusted Advisor checks needs Business (now Business Support+) or higher.")
Q("H","calculation","A company runs one EC2 instance at $0.20 per hour for 10 hours a day on 22 working days a month, instead of 24/7 for 30 days. Approximately how much does it save each month by turning the instance off outside working hours?",
 ["$100","$44","$144","$56"],
 "24/7 cost = 720 h × $0.20 = $144. Working-hours cost = 220 h × $0.20 = $44. Saving = $144 − $44 = $100.")
