# Chapter 1: Cloud computing foundations

30 questions. Click **Show answer** to check yourself.

## Easy

### CLF-1001 · direct · Cloud computing and characteristics

What is cloud computing?

- **A.** The on-demand delivery of IT resources over the internet with pay-as-you-go pricing
- **B.** Renting a fixed number of servers on a 5-year contract
- **C.** Buying servers and hosting them in your own data centre
- **D.** Installing software on employees' laptops

<details><summary>Show answer</summary>

**Answer: A**

AWS defines cloud computing as on-demand delivery of compute, storage, databases and other IT resources over the internet, paid for as you go.

</details>

### CLF-1002 · direct · Cloud computing and characteristics

Which of the following is one of the six advantages of cloud computing described by AWS?

- **A.** Go global in minutes
- **B.** Run your own data centres
- **C.** Lock in long-term hardware contracts
- **D.** Pay for peak capacity at all times

<details><summary>Show answer</summary>

**Answer: A**

The six advantages: trade fixed for variable expense, economies of scale, stop guessing capacity, speed and agility, stop spending on data centres, go global in minutes.

</details>

### CLF-1003 · direct · Cloud computing and characteristics

Which essential characteristic of cloud computing allows a user to provision servers without contacting the provider's staff?

- **A.** On-demand self-service
- **B.** Broad network access
- **C.** Resource pooling
- **D.** Measured service

<details><summary>Show answer</summary>

**Answer: A**

On-demand self-service means consumers provision resources themselves through a portal or API, with no human interaction.

</details>

### CLF-1004 · direct · Cloud computing and characteristics

Which cloud characteristic means that usage is monitored and the customer pays only for what is consumed?

- **A.** Rapid elasticity
- **B.** On-demand self-service
- **C.** Resource pooling
- **D.** Measured service

<details><summary>Show answer</summary>

**Answer: D**

Measured service: resource usage is metered, controlled and reported, enabling pay-per-use billing.

</details>

### CLF-1005 · direct · Cloud computing and characteristics

How many questions are on the AWS Certified Cloud Practitioner (CLF-C02) exam, including unscored questions?

- **A.** 100
- **B.** 50
- **C.** 65
- **D.** 75

<details><summary>Show answer</summary>

**Answer: C**

CLF-C02 has 65 questions (50 scored and 15 unscored) in 90 minutes.

</details>

### CLF-1016 · direct · Access methods and shared responsibility

Which AWS tool provides a web-based graphical interface for managing AWS services?

- **A.** AWS CloudFormation
- **B.** AWS Management Console
- **C.** AWS CLI
- **D.** AWS SDK

<details><summary>Show answer</summary>

**Answer: B**

The Management Console is the browser-based UI. The CLI and SDKs are programmatic.

</details>

### CLF-1017 · direct · Access methods and shared responsibility

A developer wants to call AWS services directly from a Python application. What should the developer use?

- **A.** An AWS SDK (for example, boto3)
- **B.** The AWS Management Console
- **C.** AWS CloudShell only
- **D.** AWS Artifact

<details><summary>Show answer</summary>

**Answer: A**

SDKs provide language-specific libraries that call AWS APIs from application code.

</details>

### CLF-1018 · direct · Access methods and shared responsibility

Under the AWS shared responsibility model, which of the following is a responsibility of AWS?

- **A.** Physical security of data centres
- **B.** Encrypting customer data
- **C.** Configuring security groups
- **D.** Managing IAM user permissions

<details><summary>Show answer</summary>

**Answer: A**

AWS is responsible for security OF the cloud, including the facilities. The other items are customer responsibilities.

</details>

### CLF-1019 · direct · Access methods and shared responsibility

Which service provides a browser-based shell that is already authenticated with the user's console credentials and has the AWS CLI preinstalled?

- **A.** AWS CloudShell
- **B.** Amazon EC2 Instance Connect
- **C.** AWS Cloud9
- **D.** AWS Systems Manager

<details><summary>Show answer</summary>

**Answer: A**

CloudShell is a pre-authenticated browser terminal with the AWS CLI, at no extra charge.

</details>

## Medium

### CLF-1006 · scenario · Cloud computing and characteristics

A start-up does not want to spend money on servers before it knows whether its product will succeed. Which benefit of the AWS Cloud addresses this concern?

- **A.** Go global in minutes
- **B.** Increase speed and agility
- **C.** Trade fixed expense for variable expense
- **D.** Benefit from massive economies of scale

<details><summary>Show answer</summary>

**Answer: C**

Paying only for what you use instead of large upfront hardware purchases is trading capital (fixed) expense for variable expense.

</details>

### CLF-1007 · scenario · Cloud computing and characteristics

A retail website needs 10 servers most of the year but 60 servers during a two-week sale. Which cloud characteristic lets the company match capacity to this demand?

- **A.** Resource pooling
- **B.** On-demand self-service
- **C.** Broad network access
- **D.** Rapid elasticity

<details><summary>Show answer</summary>

**Answer: D**

Rapid elasticity means resources can scale out and in quickly, often automatically, to match demand.

</details>

### CLF-1008 · direct · Cloud computing and characteristics

Which statement BEST describes the 'benefit from massive economies of scale' advantage?

- **A.** Customers no longer need to forecast capacity
- **B.** Customers can deploy to many Regions quickly
- **C.** Customers can experiment quickly and cheaply
- **D.** Because AWS aggregates usage from many customers, it can offer lower pay-as-you-go prices

<details><summary>Show answer</summary>

**Answer: D**

AWS's huge combined usage lowers its costs, which is passed on as lower prices. The other options are different advantages.

</details>

### CLF-1009 · direct · Cloud computing and characteristics

Which of the following are essential characteristics of cloud computing as defined by NIST? (Select TWO.)

- **A.** Fixed monthly pricing
- **B.** Resource pooling
- **C.** Dedicated hardware for each customer
- **D.** Manual provisioning by the provider
- **E.** Broad network access

<details><summary>Show answer</summary>

**Answer: B, E**

The five NIST characteristics are on-demand self-service, broad network access, resource pooling, rapid elasticity and measured service.

</details>

### CLF-1020 · scenario · Access methods and shared responsibility

A company runs its own web application on Amazon EC2. Under the shared responsibility model, which task is the company's responsibility?

- **A.** Maintaining the hypervisor
- **B.** Applying security patches to the guest operating system
- **C.** Securing the AWS global network
- **D.** Replacing failed physical disks

<details><summary>Show answer</summary>

**Answer: B**

For IaaS (EC2), the customer manages the guest OS and above. Hardware, hypervisor and network are AWS's.

</details>

### CLF-1021 · scenario · Access methods and shared responsibility

A company uses Amazon RDS for its database. Which task does AWS perform for the company under the shared responsibility model?

- **A.** Creating database user accounts
- **B.** Classifying the data stored in the database
- **C.** Deciding which networks can reach the database
- **D.** Patching the database engine and underlying operating system

<details><summary>Show answer</summary>

**Answer: D**

RDS is managed: AWS patches the OS and engine. Users, network access rules and data remain customer responsibilities.

</details>

### CLF-1022 · direct · Access methods and shared responsibility

Which of the following AWS services are global rather than Regional? (Select TWO.)

- **A.** AWS Identity and Access Management (IAM)
- **B.** Amazon Route 53
- **C.** Amazon EBS
- **D.** Amazon RDS
- **E.** Amazon EC2

<details><summary>Show answer</summary>

**Answer: A, B**

IAM and Route 53 (and CloudFront) are global services. EC2, EBS and RDS run in a Region.

</details>

### CLF-1023 · scenario · Access methods and shared responsibility

A system administrator wants to run the same set of AWS commands every night from a scheduled script. Which access method is MOST appropriate?

- **A.** AWS Support Center
- **B.** AWS CLI
- **C.** AWS Management Console
- **D.** AWS Marketplace

<details><summary>Show answer</summary>

**Answer: B**

The CLI is designed for scripting and automation from a terminal.

</details>

## Medium hard

### CLF-1010 · tricky · Cloud computing and characteristics

A company says: 'Moving to AWS lets us experiment with new ideas in days instead of months, and shut them down cheaply if they fail.' Which advantage does this describe?

- **A.** Increase speed and agility
- **B.** Trade fixed expense for variable expense
- **C.** Benefit from massive economies of scale
- **D.** Stop guessing capacity

<details><summary>Show answer</summary>

**Answer: A**

Faster experimentation and delivery is 'increase speed and agility'. 'Stop guessing capacity' is about sizing, not speed.

</details>

### CLF-1011 · tricky · Cloud computing and characteristics

Which of the following is NOT one of the six advantages of cloud computing listed by AWS?

- **A.** Stop guessing capacity
- **B.** Stop spending money running and maintaining data centres
- **C.** Guaranteed 100% uptime for all workloads
- **D.** Go global in minutes

<details><summary>Show answer</summary>

**Answer: C**

AWS doesn't promise 100% uptime. The other three are on the official list of six advantages.

</details>

### CLF-1012 · scenario · Cloud computing and characteristics

Many customers' workloads run on the same physical AWS hardware, and resources are assigned dynamically to whoever needs them. Which characteristic is this?

- **A.** Broad network access
- **B.** Rapid elasticity
- **C.** Resource pooling
- **D.** Measured service

<details><summary>Show answer</summary>

**Answer: C**

Resource pooling (multi-tenancy) serves many customers from shared physical resources assigned on demand.

</details>

### CLF-1024 · tricky · Access methods and shared responsibility

Which responsibility is shared between AWS and the customer?

- **A.** Patch management
- **B.** Physical security of facilities
- **C.** Hypervisor maintenance
- **D.** Customer data classification

<details><summary>Show answer</summary>

**Answer: A**

Patch management is a shared control: AWS patches infrastructure, customers patch their guest OS and applications. Physical security and hypervisors are AWS-only; data classification is customer-only.

</details>

### CLF-1025 · scenario · Access methods and shared responsibility

An S3 bucket containing customer records was found to be publicly readable. Who was responsible for preventing this under the shared responsibility model?

- **A.** AWS, because S3 is a managed service
- **B.** The internet service provider
- **C.** The customer, because bucket permissions are customer configuration
- **D.** AWS and the customer equally

<details><summary>Show answer</summary>

**Answer: C**

Access configuration is always the customer's responsibility (security IN the cloud), even on managed services.

</details>

### CLF-1026 · direct · Access methods and shared responsibility

Which statement about AWS CloudShell is TRUE?

- **A.** It is a paid EC2 instance that runs in your VPC
- **B.** It provides a pre-authenticated command line in the browser with persistent storage per Region at no additional charge
- **C.** It can only be used from the AWS mobile app
- **D.** It is used to host production web applications

<details><summary>Show answer</summary>

**Answer: B**

CloudShell gives a free, pre-authenticated shell with 1 GB of persistent storage per Region. It is not for hosting apps.

</details>

## Hard

### CLF-1013 · tricky · Cloud computing and characteristics

A manager says that moving to the cloud will 'turn our operating expenses into capital expenses'. Why is this statement incorrect?

- **A.** The cloud only affects network costs
- **B.** The cloud requires buying servers upfront
- **C.** The cloud has no expenses at all
- **D.** The cloud does the opposite: it replaces upfront capital expense (CapEx) with variable operating expense (OpEx)

<details><summary>Show answer</summary>

**Answer: D**

The cloud trades fixed CapEx for variable OpEx, not the other way round. This reversal is a common exam trap.

</details>

### CLF-1014 · scenario · Cloud computing and characteristics

A company previously bought servers sized for its yearly peak, leaving 70% of capacity idle most of the year. After moving to AWS it scales with real demand. Which TWO advantages has it gained MOST directly? (Select TWO.)

- **A.** Eliminate all security responsibilities
- **B.** Go global in minutes
- **C.** Stop guessing capacity
- **D.** Benefit from a dedicated AWS account manager
- **E.** Trade fixed expense for variable expense

<details><summary>Show answer</summary>

**Answer: C, E**

Scaling to real demand removes the need to forecast peaks, and paying per use replaces upfront purchases. Security responsibilities remain shared.

</details>

### CLF-1015 · direct · Cloud computing and characteristics

Which statement about the CLF-C02 exam is TRUE?

- **A.** The pass mark is 720 out of 1000
- **B.** The exam has 90 questions in 65 minutes
- **C.** There is no penalty for wrong answers, so every question should be answered
- **D.** Unscored questions are marked so you can skip them

<details><summary>Show answer</summary>

**Answer: C**

CLF-C02 scores 100–1000 with a pass mark of 700, has 65 questions in 90 minutes, and unscored items are not identified.

</details>

### CLF-1027 · tricky · Access methods and shared responsibility

As a company moves from Amazon EC2 to AWS Lambda for an application, how does its share of security responsibility change?

- **A.** It stays exactly the same
- **B.** AWS takes over responsibility for the company's code and data
- **C.** It increases, because serverless is less secure
- **D.** It decreases, because AWS now manages the operating system and runtime environment

<details><summary>Show answer</summary>

**Answer: D**

The more managed the service, the more AWS handles. With Lambda, AWS manages the OS and runtime, but the customer still owns code, data and permissions.

</details>

### CLF-1028 · scenario · Access methods and shared responsibility

A company uses Amazon EC2, Amazon RDS and Amazon S3. Which responsibility belongs to the company for ALL three services?

- **A.** Patching the operating system
- **B.** Maintaining physical hardware
- **C.** Controlling who has access to the resources and data
- **D.** Patching the database engine

<details><summary>Show answer</summary>

**Answer: C**

Identity, access and data protection are always the customer's. OS patching differs by service type.

</details>

### CLF-1029 · direct · Access methods and shared responsibility

Which TWO tasks are the customer's responsibility under the shared responsibility model? (Select TWO.)

- **A.** Enabling encryption for data stored in AWS
- **B.** Maintaining the AWS global backbone network
- **C.** Configuring network firewall rules such as security groups
- **D.** Decommissioning old storage devices securely
- **E.** Patching the host OS for Lambda functions

<details><summary>Show answer</summary>

**Answer: A, C**

Firewall rules and encryption choices are security IN the cloud. Device decommissioning, the backbone and Lambda hosts are AWS's.

</details>

### CLF-1030 · tricky · Access methods and shared responsibility

A question asks which AWS access method does NOT require installing anything on the user's computer and still supports CLI commands. Which is BEST?

- **A.** AWS SDK for Java
- **B.** AWS CloudShell
- **C.** AWS CLI
- **D.** AWS Tools for PowerShell installed locally

<details><summary>Show answer</summary>

**Answer: B**

CloudShell runs in the browser with the CLI preinstalled. The CLI, SDKs and PowerShell tools must be installed locally.

</details>
