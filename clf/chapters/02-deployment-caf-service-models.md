# Chapter 2: Deployment models, CAF and service models

25 questions. Click **Show answer** to check yourself.

## Easy

### CLF-2001 · direct · Deployment models and AWS CAF

A company runs some applications in its own data centre and connects them to applications running on AWS. Which deployment model is this?

- **A.** On-premises (private cloud)
- **B.** Cloud (all-in)
- **C.** Hybrid
- **D.** Edge-only

<details><summary>Show answer</summary>

**Answer: C**

Hybrid deployment connects cloud resources with on-premises infrastructure.

</details>

### CLF-2002 · direct · Deployment models and AWS CAF

How many perspectives does the AWS Cloud Adoption Framework (AWS CAF) have?

- **A.** 8
- **B.** 5
- **C.** 4
- **D.** 6

<details><summary>Show answer</summary>

**Answer: D**

Business, People, Governance, Platform, Security and Operations.

</details>

### CLF-2003 · direct · Deployment models and AWS CAF

Which AWS CAF perspective focuses on training staff and changing organisational culture?

- **A.** Operations
- **B.** People
- **C.** Platform
- **D.** Business

<details><summary>Show answer</summary>

**Answer: B**

The People perspective covers culture, skills, training and organisational change.

</details>

### CLF-2004 · direct · Deployment models and AWS CAF

Which of the following are technical perspectives of the AWS CAF? (Select TWO.)

- **A.** Governance
- **B.** Business
- **C.** Security
- **D.** Platform
- **E.** People

<details><summary>Show answer</summary>

**Answer: C, D**

Technical: Platform, Security, Operations. Business capabilities: Business, People, Governance.

</details>

### CLF-2014 · direct · IaaS, PaaS and SaaS

Which cloud service model gives the customer the MOST control over the operating system?

- **A.** Function as a Service (FaaS)
- **B.** Software as a Service (SaaS)
- **C.** Platform as a Service (PaaS)
- **D.** Infrastructure as a Service (IaaS)

<details><summary>Show answer</summary>

**Answer: D**

With IaaS such as EC2, the customer manages the OS and everything above it.

</details>

### CLF-2015 · direct · IaaS, PaaS and SaaS

Amazon EC2 is an example of which cloud service model?

- **A.** PaaS
- **B.** On-premises
- **C.** IaaS
- **D.** SaaS

<details><summary>Show answer</summary>

**Answer: C**

EC2 provides virtual servers where you manage the OS: Infrastructure as a Service.

</details>

### CLF-2016 · direct · IaaS, PaaS and SaaS

Which AWS service is an example of Platform as a Service (PaaS)?

- **A.** AWS Elastic Beanstalk
- **B.** Amazon EBS
- **C.** Amazon VPC
- **D.** Amazon EC2

<details><summary>Show answer</summary>

**Answer: A**

Elastic Beanstalk lets you upload code while AWS manages the platform.

</details>

### CLF-2017 · direct · IaaS, PaaS and SaaS

Which cloud service model requires the LEAST management effort from the customer?

- **A.** IaaS
- **B.** SaaS
- **C.** On-premises
- **D.** PaaS

<details><summary>Show answer</summary>

**Answer: B**

With SaaS, the provider runs the complete application; the customer just uses it and manages its own data and settings.

</details>

## Medium

### CLF-2005 · scenario · Deployment models and AWS CAF

During a migration, a company wants to make sure cloud spending stays within budget and that project risks are tracked. Which AWS CAF perspective addresses this?

- **A.** Governance
- **B.** Platform
- **C.** People
- **D.** Operations

<details><summary>Show answer</summary>

**Answer: A**

Governance covers programme management, risk and cost control.

</details>

### CLF-2006 · scenario · Deployment models and AWS CAF

A company's architects are designing the network, landing zone and compute architecture for workloads moving to AWS. Which AWS CAF perspective does this belong to?

- **A.** People
- **B.** Platform
- **C.** Business
- **D.** Governance

<details><summary>Show answer</summary>

**Answer: B**

The Platform perspective covers designing and building the cloud platform's architecture.

</details>

### CLF-2007 · scenario · Deployment models and AWS CAF

After migrating, a company wants to monitor application health and respond to incidents to meet agreed service levels. Which AWS CAF perspective applies?

- **A.** Governance
- **B.** Security
- **C.** Business
- **D.** Operations

<details><summary>Show answer</summary>

**Answer: D**

Operations ensures cloud services are delivered at levels agreed with the business: monitoring, incidents, health.

</details>

### CLF-2018 · scenario · IaaS, PaaS and SaaS

A company wants to use a fully hosted email service that its staff access through a browser, without managing any servers or software. Which service model is this?

- **A.** SaaS
- **B.** IaaS
- **C.** Hybrid
- **D.** PaaS

<details><summary>Show answer</summary>

**Answer: A**

Using finished software delivered over the internet is SaaS (for example Amazon WorkMail).

</details>

### CLF-2019 · direct · IaaS, PaaS and SaaS

In the PaaS model, which layer does the CUSTOMER manage?

- **A.** The operating system
- **B.** The physical servers
- **C.** The runtime and middleware
- **D.** The application code and data

<details><summary>Show answer</summary>

**Answer: D**

In PaaS, the provider manages the OS, runtime and infrastructure. The customer manages the app and its data.

</details>

### CLF-2020 · scenario · IaaS, PaaS and SaaS

A team wants to deploy a Node.js application by uploading code. AWS should handle provisioning, load balancing and scaling. Which option fits BEST?

- **A.** AWS Outposts
- **B.** AWS Elastic Beanstalk
- **C.** Amazon WorkMail
- **D.** Amazon EC2 instances configured manually

<details><summary>Show answer</summary>

**Answer: B**

Elastic Beanstalk is the AWS PaaS that deploys uploaded code and manages capacity and scaling.

</details>

## Medium hard

### CLF-2008 · direct · Deployment models and AWS CAF

What is the correct order of the phases in the AWS CAF cloud transformation journey?

- **A.** Plan, Build, Run, Optimise
- **B.** Assess, Mobilise, Migrate, Modernise
- **C.** Envision, Align, Launch, Scale
- **D.** Align, Envision, Scale, Launch

<details><summary>Show answer</summary>

**Answer: C**

The CAF journey is Envision → Align → Launch → Scale. 'Assess, Mobilise, Migrate' is the migration process, a common distractor.

</details>

### CLF-2009 · tricky · Deployment models and AWS CAF

A CFO wants to show how a cloud migration will increase revenue and reduce costs. Which AWS CAF perspective is MOST relevant?

- **A.** Governance
- **B.** People
- **C.** Operations
- **D.** Business

<details><summary>Show answer</summary>

**Answer: D**

Linking cloud investment to business outcomes such as revenue is the Business perspective. Governance is about managing risk and cost controls during the programme.

</details>

### CLF-2010 · scenario · Deployment models and AWS CAF

A government agency must keep certain systems on premises for regulatory reasons but wants to use AWS for its public website. Which deployment model fits?

- **A.** On-premises only
- **B.** Cloud (all-in)
- **C.** Multi-Region
- **D.** Hybrid

<details><summary>Show answer</summary>

**Answer: D**

Keeping some systems on premises while using AWS for others is hybrid.

</details>

### CLF-2021 · tricky · IaaS, PaaS and SaaS

Who is responsible for the customer's data in a SaaS model?

- **A.** The customer
- **B.** The cloud's underlying IaaS provider
- **C.** The SaaS provider only
- **D.** Nobody, because SaaS has no data

<details><summary>Show answer</summary>

**Answer: A**

The customer always owns and is responsible for its data, in every service model.

</details>

### CLF-2022 · direct · IaaS, PaaS and SaaS

Which of the following correctly matches each AWS service to a service model? (Select TWO.)

- **A.** AWS Elastic Beanstalk – PaaS
- **B.** AWS Elastic Beanstalk – SaaS
- **C.** Amazon EC2 – IaaS
- **D.** Amazon EC2 – SaaS
- **E.** Amazon WorkMail – IaaS

<details><summary>Show answer</summary>

**Answer: A, C**

EC2 is IaaS and Beanstalk is PaaS. WorkMail is SaaS.

</details>

## Hard

### CLF-2011 · tricky · Deployment models and AWS CAF

Which statement about deployment models is FALSE?

- **A.** A hybrid deployment means using two different public cloud providers
- **B.** Hybrid deployments often connect through VPN or AWS Direct Connect
- **C.** An all-in cloud deployment runs every component in the cloud
- **D.** On-premises (private cloud) uses virtualisation in the company's own data centre

<details><summary>Show answer</summary>

**Answer: A**

Hybrid means cloud plus on-premises. Using two cloud providers is multi-cloud, a different concept.

</details>

### CLF-2012 · scenario · Deployment models and AWS CAF

A company's CISO wants to make sure data is protected, identities are managed and threats are detected during the cloud migration. Which AWS CAF perspective covers these concerns?

- **A.** Governance
- **B.** Platform
- **C.** Operations
- **D.** Security

<details><summary>Show answer</summary>

**Answer: D**

The Security perspective covers confidentiality, integrity and availability: identity, data protection, detection and incident response.

</details>

### CLF-2013 · scenario · Deployment models and AWS CAF

An IT director notices that operations staff lack cloud skills and new job roles are needed. Budget tracking is already in place. Which AWS CAF perspective should the director focus on?

- **A.** Governance
- **B.** Business
- **C.** Platform
- **D.** People

<details><summary>Show answer</summary>

**Answer: D**

Skills gaps and new roles are People concerns. Budget tracking (Governance) is already handled.

</details>

### CLF-2023 · tricky · IaaS, PaaS and SaaS

Amazon RDS patches the database engine and operating system for customers, but customers still manage their data, users and network access. Which description is MOST accurate?

- **A.** A managed service that behaves like PaaS
- **B.** Pure IaaS, because it runs on EC2
- **C.** SaaS, because AWS runs everything
- **D.** An on-premises deployment

<details><summary>Show answer</summary>

**Answer: A**

RDS is a managed (PaaS-like) service: AWS manages the platform, the customer manages the database contents and access.

</details>

### CLF-2024 · scenario · IaaS, PaaS and SaaS

A company needs full control of a custom operating system configuration and a specialised kernel module for its application. Which service model must it use?

- **A.** PaaS
- **B.** SaaS
- **C.** Serverless (FaaS)
- **D.** IaaS

<details><summary>Show answer</summary>

**Answer: D**

Only IaaS gives control of the OS and kernel. PaaS, SaaS and serverless hide the OS.

</details>

### CLF-2025 · tricky · IaaS, PaaS and SaaS

If forced to choose between IaaS and PaaS, how would AWS Lambda usually be classified, and why?

- **A.** IaaS, because you manage the operating system
- **B.** Closer to PaaS, because AWS manages the servers and runtime and you provide only code
- **C.** SaaS, because it is finished software
- **D.** IaaS, because it runs on servers

<details><summary>Show answer</summary>

**Answer: B**

Lambda is serverless (FaaS). Like PaaS, you supply code while AWS manages the OS, runtime and scaling.

</details>
