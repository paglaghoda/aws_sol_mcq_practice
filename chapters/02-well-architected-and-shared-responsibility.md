# Chapter 2: Well-Architected and shared responsibility

70 questions. Click **Show answer** to check yourself.

## Easy

### C2-001 · direct · session 3

How many pillars does the AWS Well-Architected Framework have?

- **A.** 6
- **B.** 7
- **C.** 4
- **D.** 5

<details><summary>Show answer</summary>

**Answer: A**

Operational excellence, Security, Reliability, Performance efficiency, Cost optimisation and Sustainability.

</details>

### C2-002 · direct · session 3

Which pillar was added to the Well-Architected Framework most recently?

- **A.** Sustainability
- **B.** Reliability
- **C.** Security
- **D.** Operational excellence

<details><summary>Show answer</summary>

**Answer: A**

Sustainability became the sixth pillar in 2021.

</details>

### C2-003 · direct · session 3

Which pillar focuses on running and monitoring systems and continually improving processes, including infrastructure as code?

- **A.** Reliability
- **B.** Operational excellence
- **C.** Cost optimisation
- **D.** Performance efficiency

<details><summary>Show answer</summary>

**Answer: B**

Operational excellence covers operations as code, small reversible changes and learning from failures.

</details>

### C2-004 · direct · session 3

Which pillar focuses on a workload's ability to recover from failures and meet demand?

- **A.** Security
- **B.** Reliability
- **C.** Sustainability
- **D.** Operational excellence

<details><summary>Show answer</summary>

**Answer: B**

Reliability covers automatic recovery, horizontal scaling and testing recovery procedures.

</details>

### C2-005 · direct · session 3

Which pillar is MOST concerned with protecting data at rest and in transit?

- **A.** Reliability
- **B.** Security
- **C.** Cost optimisation
- **D.** Performance efficiency

<details><summary>Show answer</summary>

**Answer: B**

Data protection, identity, detection and traceability are part of the Security pillar.

</details>

### C2-006 · direct · session 3

Which free AWS service reviews your workloads against Well-Architected best practices?

- **A.** AWS Config Conformance Packs
- **B.** AWS Artifact
- **C.** AWS Well-Architected Tool
- **D.** AWS Trusted Advisor Priority

<details><summary>Show answer</summary>

**Answer: C**

The Well-Architected Tool asks questions about a workload and produces a list of risks and an improvement plan.

</details>

### C2-007 · direct · session 3

Which is one of the Well-Architected general design principles?

- **A.** Avoid automation to reduce risk
- **B.** Stop guessing your capacity needs
- **C.** Test only in development, never at production scale
- **D.** Make large changes infrequently

<details><summary>Show answer</summary>

**Answer: B**

The principles: stop guessing capacity, test at production scale, automate, allow evolutionary architectures, drive with data, improve through game days.

</details>

### C2-008 · direct · session 3

Using AWS Graviton instances and right-sizing to reduce energy use maps BEST to which pillar?

- **A.** Security
- **B.** Reliability
- **C.** Operational excellence
- **D.** Sustainability

<details><summary>Show answer</summary>

**Answer: D**

Sustainability focuses on reducing the environmental impact of workloads, for example through efficient hardware and higher utilisation.

</details>

### C2-009 · direct · session 3

In a classic three-tier architecture, which tier is usually the ONLY one exposed to the internet?

- **A.** All tiers equally
- **B.** The database tier
- **C.** The application tier
- **D.** The web (presentation) tier

<details><summary>Show answer</summary>

**Answer: D**

Only the web tier (often behind a load balancer) faces the internet. App and data tiers sit in private subnets.

</details>

### C2-010 · direct · session 3

Which pillar does using Spot Instances and Savings Plans MOST directly support?

- **A.** Cost optimisation
- **B.** Security
- **C.** Reliability
- **D.** Operational excellence

<details><summary>Show answer</summary>

**Answer: A**

Choosing the right pricing model to pay only for what you need is part of Cost optimisation.

</details>

### C2-011 · direct · session 3

Adding Amazon CloudFront and Amazon ElastiCache to reduce latency maps to which pillar?

- **A.** Security
- **B.** Cost optimisation
- **C.** Sustainability
- **D.** Performance efficiency

<details><summary>Show answer</summary>

**Answer: D**

Using caching and global edge delivery to serve users faster is Performance efficiency.

</details>

### C2-012 · direct · session 3

Running practice failure events ('game days') supports which design principle?

- **A.** Improve through game days
- **B.** Automate to make experimentation easier
- **C.** Stop guessing capacity
- **D.** Drive architectures using data

<details><summary>Show answer</summary>

**Answer: A**

Game days simulate failures to test and improve operations and recovery.

</details>

### C2-036 · direct · session 4

Under the shared responsibility model, who is responsible for the physical security of AWS data centres?

- **A.** An external auditor
- **B.** The customer
- **C.** AWS
- **D.** Shared equally

<details><summary>Show answer</summary>

**Answer: C**

AWS is responsible for security OF the cloud, including facilities and hardware.

</details>

### C2-037 · direct · session 4

Who is responsible for patching the guest operating system on an Amazon EC2 instance?

- **A.** AWS for Linux, the customer for Windows
- **B.** AWS
- **C.** The customer
- **D.** Nobody; EC2 patches itself

<details><summary>Show answer</summary>

**Answer: C**

EC2 is IaaS. The customer manages the guest OS, including patches.

</details>

### C2-038 · direct · session 4

Who is responsible for patching the operating system that runs an Amazon RDS database?

- **A.** The database vendor
- **B.** AWS
- **C.** The customer
- **D.** The customer, during the maintenance window

<details><summary>Show answer</summary>

**Answer: B**

RDS is managed: AWS patches the underlying OS and the database engine (in the maintenance window you choose).

</details>

### C2-039 · direct · session 4

Who is responsible for configuring security group rules on EC2 instances?

- **A.** It is automatic
- **B.** AWS
- **C.** AWS Support
- **D.** The customer

<details><summary>Show answer</summary>

**Answer: D**

Network configuration such as security groups is part of security IN the cloud, which is the customer's job.

</details>

### C2-040 · direct · session 4

Who decides whether data stored in Amazon S3 is encrypted and how?

- **A.** AWS alone
- **B.** The customer's ISP
- **C.** The S3 service team
- **D.** The customer

<details><summary>Show answer</summary>

**Answer: D**

Data protection choices are the customer's. S3 encrypts new objects with SSE-S3 by default, but the customer chooses the configuration.

</details>

### C2-041 · direct · session 4

What should you do FIRST after creating a new AWS account?

- **A.** Enable MFA on the root user
- **B.** Delete the default VPC
- **C.** Purchase Reserved Instances
- **D.** Create access keys for the root user

<details><summary>Show answer</summary>

**Answer: A**

Securing the root user with MFA is the first step. Root access keys should never be created.

</details>

### C2-042 · direct · session 4

Which TWO tasks are AWS's responsibility? (Choose TWO.)

- **A.** Replacing failed physical disks
- **B.** Maintaining the hypervisor (virtualisation layer)
- **C.** Configuring your security groups
- **D.** Encrypting customer application data
- **E.** Writing IAM policies for your users

<details><summary>Show answer</summary>

**Answer: A, B**

AWS owns the infrastructure layers: hardware, facilities, network and virtualisation. IAM, encryption choices and SGs belong to the customer.

</details>

### C2-043 · direct · session 4

'Security OF the cloud' refers to:

- **A.** AWS protecting the infrastructure that runs all AWS services
- **B.** The customer's firewall configuration
- **C.** IAM user passwords
- **D.** The customer protecting their data

<details><summary>Show answer</summary>

**Answer: A**

AWS is responsible for security of the cloud; the customer is responsible for security in the cloud.

</details>

### C2-044 · direct · session 4

Which service can alert you when your estimated AWS charges exceed a set amount?

- **A.** AWS Shield
- **B.** AWS Budgets
- **C.** AWS Artifact
- **D.** Amazon Inspector

<details><summary>Show answer</summary>

**Answer: B**

AWS Budgets sends alerts when actual or forecast costs or usage pass a threshold. CloudWatch billing alarms are an alternative.

</details>

### C2-045 · direct · session 4

Which statement about root user access keys is a best practice?

- **A.** Create them for daily automation
- **B.** Do not create them; delete any that exist
- **C.** Rotate them every year and keep using them
- **D.** Share them with administrators

<details><summary>Show answer</summary>

**Answer: B**

Root access keys give unrestricted access, so AWS recommends never creating them.

</details>

### C2-069 · direct · session 4

Which statement BEST describes 'security IN the cloud'?

- **A.** The hypervisor's isolation of instances
- **B.** The customer's responsibility for what they build and store on AWS
- **C.** AWS's responsibility for the global network
- **D.** AWS's responsibility for data-centre guards

<details><summary>Show answer</summary>

**Answer: B**

Security IN the cloud covers customer data, identities, configuration, guest OS and applications.

</details>

### C2-070 · calculation · session 4

An AWS Budget is set to $500 per month with alerts at 50%, 80% and 100% of actual spend. How many alerts will have been sent by the time spend reaches $420?

- **A.** 3
- **B.** 2
- **C.** 0
- **D.** 1

<details><summary>Show answer</summary>

**Answer: B**

The thresholds are $250, $400 and $500. Spend of $420 has passed $250 and $400, so 2 alerts.

</details>

## Medium

### C2-013 · scenario · session 3

A web application runs on one large EC2 instance and goes offline when that instance fails. Which change BEST follows the Reliability pillar?

- **A.** Move to an even larger instance
- **B.** Enable termination protection
- **C.** Run multiple smaller instances in an Auto Scaling group across two AZs behind a load balancer
- **D.** Take daily snapshots of the instance

<details><summary>Show answer</summary>

**Answer: C**

Reliability favours horizontal scaling across failure domains with automatic recovery. A larger instance is still a single point of failure.

</details>

### C2-014 · scenario · session 3

A team applies changes to production by logging in and editing servers by hand, and mistakes are common. Which practice BEST addresses this under Operational excellence?

- **A.** Define infrastructure as code (for example AWS CloudFormation) and make small, reversible changes
- **B.** Make changes less often but in large batches
- **C.** Give more people administrator access
- **D.** Disable monitoring to reduce noise

<details><summary>Show answer</summary>

**Answer: A**

Operations as code and small, frequent, reversible changes reduce human error.

</details>

### C2-015 · scenario · session 3

An order processing system loses orders when the payment tier is slow. Which pattern BEST improves resilience?

- **A.** Increase the timeout on the web tier
- **B.** Decouple tiers with an Amazon SQS queue
- **C.** Use a single AZ to reduce network hops
- **D.** Put both tiers on the same instance

<details><summary>Show answer</summary>

**Answer: B**

A queue absorbs bursts and retries, so a slow downstream tier doesn't cause failures upstream.

</details>

### C2-016 · direct · session 3

Which TWO are characteristics of a highly available web architecture on AWS? (Choose TWO.)

- **A.** All instances in a single subnet
- **B.** Load balancer distributing traffic across multiple AZs
- **C.** Database configured for Multi-AZ failover
- **D.** Static IP on one EC2 instance
- **E.** One very large instance

<details><summary>Show answer</summary>

**Answer: B, C**

HA removes single points of failure: instances across AZs behind a load balancer and a Multi-AZ database.

</details>

### C2-017 · tricky · session 3

Scaling vertically versus horizontally: which is preferred by the Reliability pillar and why?

- **A.** Horizontal, because many small resources reduce the impact of a single failure
- **B.** Vertical, because it's cheaper
- **C.** Vertical, because a bigger instance never fails
- **D.** Neither; Reliability doesn't consider scaling

<details><summary>Show answer</summary>

**Answer: A**

Horizontal scaling spreads load across many resources, so one failure affects only a small part of the workload.

</details>

### C2-018 · scenario · session 3

A company wants a free, structured review of an important workload to find high-risk issues, and wants to track improvements over time. Which should they use?

- **A.** AWS Outposts
- **B.** AWS Cost Explorer
- **C.** Amazon Inspector
- **D.** AWS Well-Architected Tool with milestones

<details><summary>Show answer</summary>

**Answer: D**

The Well-Architected Tool records answers, identifies high and medium risks, and lets you save milestones to track progress.

</details>

### C2-019 · tricky · session 3

An exam option states: 'Running the Well-Architected Tool will automatically fix the high-risk issues it finds.' Is this correct?

- **A.** Yes, it remediates automatically
- **B.** No, the tool reviews and recommends but doesn't change resources
- **C.** Only when AWS Config is enabled
- **D.** Yes, but only for security issues

<details><summary>Show answer</summary>

**Answer: B**

The Well-Architected Tool is a review and reporting tool. You have to implement the improvements yourself.

</details>

### C2-020 · scenario · session 3

Static images on a web app are served from EC2 instances, using CPU and increasing cost. Which change BEST improves performance efficiency and cost?

- **A.** Store images in Amazon S3 and serve them through Amazon CloudFront
- **B.** Add more EC2 instances to serve images
- **C.** Store images on instance store volumes
- **D.** Serve images from the database

<details><summary>Show answer</summary>

**Answer: A**

Offloading static content to S3 + CloudFront removes the load from instances and caches content near users.

</details>

### C2-021 · direct · session 3

Which pillar's design principles include 'go global in minutes' and 'use serverless architectures'?

- **A.** Security
- **B.** Reliability
- **C.** Performance efficiency
- **D.** Operational excellence

<details><summary>Show answer</summary>

**Answer: C**

Performance efficiency includes democratising advanced technologies, going global in minutes, using serverless, and experimenting more often.

</details>

### C2-022 · direct · session 3

'Implement a strong identity foundation' and 'enable traceability' are design principles of which pillar?

- **A.** Reliability
- **B.** Security
- **C.** Cost optimisation
- **D.** Operational excellence

<details><summary>Show answer</summary>

**Answer: B**

Both are Security pillar principles, along with protecting data in transit and at rest and preparing for security events.

</details>

### C2-023 · scenario · session 3

A company uses custom 'Lenses' in a review tool to add questions specific to serverless applications. Which service is this?

- **A.** Amazon CloudWatch
- **B.** AWS Systems Manager
- **C.** AWS Well-Architected Tool
- **D.** AWS CloudFormation

<details><summary>Show answer</summary>

**Answer: C**

The Well-Architected Tool supports lenses such as the Serverless, SaaS and Machine Learning lenses.

</details>

### C2-033 · tricky · session 3

Which pillar would a question MOST likely be testing if it mentions 'CloudTrail logs', 'KMS keys' and 'least privilege'?

- **A.** Security
- **B.** Sustainability
- **C.** Performance efficiency
- **D.** Reliability

<details><summary>Show answer</summary>

**Answer: A**

Traceability, encryption and least privilege are all Security pillar concepts.

</details>

### C2-046 · scenario · session 4

A company runs MySQL on EC2. Who is responsible for installing MySQL security patches?

- **A.** AWS
- **B.** The customer
- **C.** Oracle
- **D.** AWS, because it is a database

<details><summary>Show answer</summary>

**Answer: B**

On EC2 the customer manages everything above the hypervisor, including the database software.

</details>

### C2-047 · scenario · session 4

A company moves its MySQL database from EC2 to Amazon RDS for MySQL. Which responsibility moves from the customer to AWS?

- **A.** Configuring security group rules
- **B.** Deciding whether to encrypt data
- **C.** Managing database user accounts
- **D.** Patching the database engine and the underlying OS

<details><summary>Show answer</summary>

**Answer: D**

With RDS, AWS handles OS and engine patching. User accounts, network rules and encryption choices stay with the customer.

</details>

### C2-048 · tricky · session 4

An S3 bucket containing customer records was found publicly readable. Under the shared responsibility model, who was responsible for preventing this?

- **A.** The customer
- **B.** Shared equally
- **C.** AWS
- **D.** The customer's internet provider

<details><summary>Show answer</summary>

**Answer: A**

Bucket policies, ACLs and Block Public Access settings are customer configuration: security IN the cloud.

</details>

### C2-049 · scenario · session 4

A company wants an email alert when its monthly spending is forecast to exceed $1,000. What is the simplest solution?

- **A.** Use AWS Trusted Advisor
- **B.** Write a Lambda function to poll the billing API hourly
- **C.** Create an AWS Budget with a forecasted-cost alert
- **D.** Enable CloudTrail

<details><summary>Show answer</summary>

**Answer: C**

AWS Budgets supports forecast-based alerts out of the box.

</details>

### C2-050 · tricky · session 4

An engineer tries to create a CloudWatch billing alarm in ap-south-1 but can't find billing metrics. What is the MOST likely cause?

- **A.** Billing alarms are only available to root users
- **B.** Billing metrics are only available in us-east-1, after enabling billing alerts
- **C.** CloudWatch doesn't support billing
- **D.** The account has no IAM users

<details><summary>Show answer</summary>

**Answer: B**

Estimated charges metrics are published in us-east-1 (N. Virginia), and 'Receive Billing Alerts' must be turned on first.

</details>

### C2-051 · direct · session 4

For AWS Lambda, which is the customer's responsibility?

- **A.** The function code and its IAM permissions
- **B.** Scaling the underlying servers
- **C.** Patching the runtime host OS
- **D.** Physical security of the data centre

<details><summary>Show answer</summary>

**Answer: A**

With serverless, AWS manages the infrastructure and runtime environment. You own the code, configuration and permissions.

</details>

### C2-052 · direct · session 4

Which TWO steps are recommended when securing a new AWS account? (Choose TWO.)

- **A.** Share the root password with the team
- **B.** Disable MFA to simplify sign-in
- **C.** Turn on AWS CloudTrail
- **D.** Use IAM Identity Center or an admin IAM user for daily tasks instead of root
- **E.** Create root access keys for scripts

<details><summary>Show answer</summary>

**Answer: C, D**

Lock away the root user, use separate admin identities and record API activity with CloudTrail.

</details>

### C2-053 · scenario · session 4

A security team wants to be notified automatically about threats such as unusual API calls and crypto-mining from compromised instances. Which service should be enabled?

- **A.** Amazon Macie only
- **B.** AWS Artifact
- **C.** AWS Budgets
- **D.** Amazon GuardDuty

<details><summary>Show answer</summary>

**Answer: D**

GuardDuty is a threat detection service that analyses CloudTrail, VPC Flow Logs and DNS logs.

</details>

### C2-054 · tricky · session 4

Which responsibility is SHARED between AWS and the customer in some form, depending on the service?

- **A.** Physical data-centre security
- **B.** Hypervisor maintenance
- **C.** Patch management (AWS patches the infrastructure; customers patch their guest OS and apps)
- **D.** Customer data classification

<details><summary>Show answer</summary>

**Answer: C**

Patch management, configuration management and awareness and training are shared controls. Physical security is AWS-only; data classification is customer-only.

</details>

### C2-055 · scenario · session 4

An auditor needs AWS's own compliance reports (for example SOC and ISO certifications) to prove AWS secures its infrastructure. Where can these be downloaded?

- **A.** Amazon Inspector
- **B.** AWS Config
- **C.** AWS Trusted Advisor
- **D.** AWS Artifact

<details><summary>Show answer</summary>

**Answer: D**

AWS Artifact provides on-demand access to AWS compliance reports and agreements.

</details>

### C2-068 · calculation · session 4

A company enables an AWS Budget of $3,000/month with an alert at 80% of actual spend. At what spend will the first alert trigger?

- **A.** $3,600
- **B.** $2,400
- **C.** $3,000
- **D.** $2,000

<details><summary>Show answer</summary>

**Answer: B**

80% × $3,000 = $2,400.

</details>

## Hard

### C2-024 · scenario · session 3

A three-tier app has web servers in public subnets that connect directly to an RDS instance, also in a public subnet. Which change BEST improves security without reducing availability?

- **A.** Make the database publicly accessible with a strong password
- **B.** Move app and database tiers to private subnets; allow DB access only from the app tier's security group
- **C.** Move all tiers onto one instance
- **D.** Put the database behind CloudFront

<details><summary>Show answer</summary>

**Answer: B**

Multi-tier security means only the web tier is public, and lower tiers accept traffic only from the tier above, using security group references.

</details>

### C2-025 · scenario · session 3

An application has a 99.99% availability target. Today it runs on 2 EC2 instances in one AZ with a single-AZ RDS database. Which TWO changes are MOST needed? (Choose TWO.)

- **A.** Enable detailed monitoring
- **B.** Add an Elastic IP to each instance
- **C.** Upgrade to larger EC2 instance types
- **D.** Enable RDS Multi-AZ
- **E.** Spread the EC2 instances across multiple AZs in an Auto Scaling group behind an ALB

<details><summary>Show answer</summary>

**Answer: D, E**

Both the compute and database tiers are single-AZ points of failure. Multi-AZ compute and a Multi-AZ database remove them; bigger instances or monitoring don't.

</details>

### C2-026 · tricky · session 3

A question asks which pillar is MOST improved by 'using managed services such as Amazon RDS instead of self-managed databases on EC2 to reduce the time spent on undifferentiated tasks'. Which is BEST?

- **A.** Operational excellence
- **B.** Performance efficiency
- **C.** Security
- **D.** Sustainability

<details><summary>Show answer</summary>

**Answer: A**

Reducing operational burden (patching, backups) through managed services is a core Operational excellence theme, though it touches other pillars too.

</details>

### C2-027 · scenario · session 3

An e-commerce site experiences a 10× traffic surge during sales. Today, operators add servers by hand two days in advance and remove them later. Which design best satisfies BOTH reliability and cost optimisation?

- **A.** Use an Auto Scaling group with target tracking behind an ALB across multiple AZs
- **B.** Keep 10× capacity running all year
- **C.** Use one Dedicated Host sized for peak
- **D.** Buy Reserved Instances for peak capacity

<details><summary>Show answer</summary>

**Answer: A**

Auto Scaling adds capacity when needed and removes it after, matching supply to demand (cost) while keeping the app available (reliability).

</details>

### C2-028 · tricky · session 3

Which statement about the Well-Architected pillars is MOST accurate?

- **A.** Sustainability replaces Cost optimisation
- **B.** Each pillar must be maximised independently with no trade-offs
- **C.** Pillars can involve trade-offs; for example, more redundancy improves reliability but increases cost
- **D.** Security can be traded off for cost when needed

<details><summary>Show answer</summary>

**Answer: C**

Architects balance pillars according to business needs, but security is generally not traded away.

</details>

### C2-029 · scenario · session 3

A company wants to detect that a deployment has failed and roll back automatically, using metrics instead of human judgement. Which design principles does this BEST demonstrate?

- **A.** Use economies of scale
- **B.** Automate, drive architectures using data, and make small reversible changes
- **C.** Go global in minutes
- **D.** Stop guessing capacity

<details><summary>Show answer</summary>

**Answer: B**

Metric-driven automated rollback follows 'drive with data', automation and reversible changes (Operational excellence and Reliability).

</details>

### C2-030 · scenario · session 3

A data-processing tier is CPU-bound on general purpose instances and also idle 70% of the day. Which change addresses BOTH performance efficiency and cost optimisation?

- **A.** Add an ElastiCache cluster
- **B.** Use larger general purpose instances
- **C.** Switch to compute optimised instances in an Auto Scaling group that scales on CPU
- **D.** Move to memory optimised instances running 24/7

<details><summary>Show answer</summary>

**Answer: C**

Choosing the right family (C for CPU-bound) improves performance. Scaling in when idle removes wasted capacity.

</details>

### C2-031 · tricky · session 3

Which option is NOT aligned with the Well-Architected Reliability pillar?

- **A.** Depending on a manual runbook executed by one specific engineer to fail over
- **B.** Automatically recovering from failure
- **C.** Managing change through automation
- **D.** Testing recovery procedures

<details><summary>Show answer</summary>

**Answer: A**

Reliability wants automated recovery and tested procedures, not a single person as a point of failure.

</details>

### C2-032 · direct · session 3

Which TWO are general design principles of the Well-Architected Framework? (Choose TWO.)

- **A.** Size infrastructure for maximum expected peak at all times
- **B.** Allow for evolutionary architectures
- **C.** Avoid using metrics to drive design
- **D.** Prefer large one-time deployments
- **E.** Test systems at production scale

<details><summary>Show answer</summary>

**Answer: B, E**

Evolutionary architectures and testing at production scale are core principles. The others contradict them.

</details>

### C2-034 · calculation · session 3

Two instances each have 99% availability, and the application works if at least one is running. Assuming independent failures, what is the theoretical availability of the pair?

- **A.** 98.01%
- **B.** 99.9%
- **C.** 99.99%
- **D.** 99%

<details><summary>Show answer</summary>

**Answer: C**

The app fails only when both fail: 0.01 × 0.01 = 0.0001. Availability = 1 − 0.0001 = 99.99%.

</details>

### C2-035 · calculation · session 3

A web tier (99.9% available) and a database tier (99.9% available) are both needed for the app to work. Ignoring other components, what is the combined availability?

- **A.** 99.0%
- **B.** 99.99%
- **C.** 99.9%
- **D.** About 99.8%

<details><summary>Show answer</summary>

**Answer: D**

Components in series multiply: 0.999 × 0.999 ≈ 0.998, or 99.8%. Every required component lowers overall availability.

</details>

### C2-056 · tricky · session 4

A company uses Amazon RDS. An attacker reaches the database because the security group allows port 3306 from 0.0.0.0/0 and the master password is weak. Which statement is correct?

- **A.** AWS is responsible for the password; the customer for the security group
- **B.** AWS is responsible for the security group; the customer for the password
- **C.** AWS is responsible because RDS is a managed service
- **D.** Both failures are the customer's responsibility

<details><summary>Show answer</summary>

**Answer: D**

Even on managed services, network access rules and database credentials are customer configuration.

</details>

### C2-057 · scenario · session 4

A company runs containers on AWS Fargate. Which TWO are the customer's responsibility? (Choose TWO.)

- **A.** IAM task role permissions
- **B.** Patching the Fargate host OS
- **C.** Replacing failed Fargate host hardware
- **D.** Hypervisor security
- **E.** Vulnerabilities in the container image and application code

<details><summary>Show answer</summary>

**Answer: A, E**

Fargate removes host management, but the image contents, code and permissions stay with the customer.

</details>

### C2-058 · scenario · session 4

A team asks: 'Since AWS handles security of S3, do we still need to configure encryption and bucket policies?' What is the BEST answer?

- **A.** Only if the bucket is in us-east-1
- **B.** Only for objects over 5 GB
- **C.** No, AWS fully secures customer data on S3
- **D.** Yes, access control and encryption settings are the customer's responsibility even on managed services

<details><summary>Show answer</summary>

**Answer: D**

AWS secures the S3 infrastructure. Who can access the data and how it's protected are always customer decisions.

</details>

### C2-059 · tricky · session 4

Which statement is FALSE about the shared responsibility model?

- **A.** More managed services shift more responsibility to AWS
- **B.** The customer's responsibilities are the same for EC2, RDS and Lambda
- **C.** The customer always controls who can access their data
- **D.** AWS is always responsible for physical security

<details><summary>Show answer</summary>

**Answer: B**

Responsibilities vary by service type. For example, the customer patches the OS on EC2 but not on RDS or Lambda.

</details>

### C2-060 · scenario · session 4

A new account has only the root user. A developer needs to deploy resources daily, and finance needs to see bills. Which setup is MOST secure?

- **A.** Share the root login with both, with MFA
- **B.** Create root access keys for the developer and console access for finance
- **C.** Use one shared IAM admin user for both teams
- **D.** Enable root MFA, store root credentials safely, and create least-privilege identities for the developer and finance

<details><summary>Show answer</summary>

**Answer: D**

Root is for emergency tasks only. Each person gets their own identity with only the permissions their job needs.

</details>

### C2-061 · direct · session 4

Which TWO controls are considered 'inherited' by customers from AWS? (Choose TWO.)

- **A.** Hardware lifecycle management of AWS infrastructure
- **B.** Application-level input validation
- **C.** IAM user permission design
- **D.** Physical and environmental controls of data centres
- **E.** Guest OS patching on EC2

<details><summary>Show answer</summary>

**Answer: A, D**

Customers inherit AWS's infrastructure controls. Identity, guest OS and application security are customer-owned.

</details>

### C2-062 · scenario · session 4

An EC2 instance was compromised through an unpatched vulnerability in a web framework installed by the customer. Who was responsible for patching it?

- **A.** AWS
- **B.** The framework vendor alone
- **C.** AWS, because EC2 is an AWS service
- **D.** The customer

<details><summary>Show answer</summary>

**Answer: D**

Software that customers install on EC2 (OS, middleware, frameworks, apps) is the customer's responsibility.

</details>

### C2-063 · tricky · session 4

A question asks for the MOST secure way to manage an AWS account's root user. Which option is BEST?

- **A.** Use root daily but with a long password
- **B.** Enable hardware or virtual MFA, delete root access keys, and use root only for tasks that require it
- **C.** Rotate root access keys monthly
- **D.** Disable the root user completely through an IAM policy

<details><summary>Show answer</summary>

**Answer: B**

IAM policies can't restrict or disable the root user in a standalone account. Secure it with MFA, no access keys, and rare use.

</details>

### C2-064 · calculation · session 4

An EC2-based database costs $400/month in instances and takes an engineer 10 hours/month to patch and back up at $50/hour. The equivalent RDS instance costs $650/month and needs 1 hour/month of engineer time. Which is cheaper in total each month, and by how much?

- **A.** EC2, by $250
- **B.** RDS, by $200
- **C.** They cost the same
- **D.** EC2, by $50

<details><summary>Show answer</summary>

**Answer: B**

EC2: $400 + 10 × $50 = $900. RDS: $650 + 1 × $50 = $700. RDS is cheaper by $200 once operational effort is counted.

</details>

### C2-065 · scenario · session 4

A company must prove to auditors that no one can use the root user without a physical token. Which control BEST meets this?

- **A.** Set a 64-character password
- **B.** Create an SCP that denies all root actions in the standalone account
- **C.** Assign a hardware MFA device (security key or TOTP token) to the root user
- **D.** Use a virtual MFA app on a shared phone

<details><summary>Show answer</summary>

**Answer: C**

A hardware MFA device requires physical possession. SCPs only apply in AWS Organizations member accounts, not a standalone account's root.

</details>

### C2-066 · scenario · session 4

A company runs workloads on EC2, RDS and S3. Which single responsibility is the customer's for ALL THREE services?

- **A.** Managing IAM permissions that control who can access the resources
- **B.** Maintaining the hardware
- **C.** Patching the database engine
- **D.** Patching the operating system

<details><summary>Show answer</summary>

**Answer: A**

IAM and access control are always the customer's, whatever the service type.

</details>

### C2-067 · tricky · session 4

An exam answer suggests 'Ask AWS Support to configure least-privilege IAM policies for your users to meet the shared responsibility model'. Why is this wrong?

- **A.** IAM configuration is the customer's responsibility
- **B.** Least privilege is AWS's responsibility under the model
- **C.** AWS Support can only configure EC2
- **D.** IAM policies can't express least privilege

<details><summary>Show answer</summary>

**Answer: A**

Identity and access management is always part of security IN the cloud, owned by the customer.

</details>
