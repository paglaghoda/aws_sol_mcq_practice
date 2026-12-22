# Chapter 3: AWS global infrastructure

20 questions. Click **Show answer** to check yourself.

## Easy

### CLF-3001 · direct · Global infrastructure

What is an AWS Availability Zone?

- **A.** One or more discrete data centres with redundant power, networking and connectivity in a Region
- **B.** A group of Regions
- **C.** A CloudFront cache
- **D.** A single server rack

<details><summary>Show answer</summary>

**Answer: A**

An AZ is one or more isolated data centres within a Region.

</details>

### CLF-3002 · direct · Global infrastructure

What is the minimum number of Availability Zones in an AWS Region?

- **A.** 3
- **B.** 2
- **C.** 5
- **D.** 1

<details><summary>Show answer</summary>

**Answer: A**

AWS Regions are built with at least three AZs.

</details>

### CLF-3003 · direct · Global infrastructure

Which AWS service uses edge locations to deliver content to users with low latency?

- **A.** Amazon EC2
- **B.** Amazon EBS
- **C.** Amazon CloudFront
- **D.** Amazon RDS

<details><summary>Show answer</summary>

**Answer: C**

CloudFront is AWS's content delivery network, serving cached content from edge locations.

</details>

### CLF-3004 · direct · Global infrastructure

In which year did AWS launch Amazon S3 and Amazon EC2 as public services?

- **A.** 2006
- **B.** 2010
- **C.** 2014
- **D.** 2002

<details><summary>Show answer</summary>

**Answer: A**

S3 launched in March 2006 and EC2 in August 2006.

</details>

### CLF-3005 · direct · Global infrastructure

Which factor should usually be considered FIRST when selecting an AWS Region?

- **A.** Data governance and legal compliance requirements
- **B.** The Region's launch date
- **C.** The size of the Region's data centres
- **D.** The number of edge locations worldwide

<details><summary>Show answer</summary>

**Answer: A**

Compliance requirements can rule Regions in or out before latency, service availability or price are compared.

</details>

## Medium

### CLF-3006 · scenario · Global infrastructure

A company wants its application to keep running if a single data centre fails. What should it do?

- **A.** Use a Local Zone only
- **B.** Deploy the application in a single larger instance
- **C.** Deploy the application across multiple Availability Zones
- **D.** Deploy the application to an edge location

<details><summary>Show answer</summary>

**Answer: C**

High availability within a Region is achieved by spreading resources across multiple AZs.

</details>

### CLF-3007 · scenario · Global infrastructure

A gaming company needs single-digit millisecond latency for users in a large city that does not have an AWS Region. Which AWS infrastructure offering should it use?

- **A.** Amazon S3 Glacier
- **B.** AWS Local Zones
- **C.** AWS Organizations
- **D.** Additional Availability Zones

<details><summary>Show answer</summary>

**Answer: B**

Local Zones place compute and storage close to large population centres for very low latency.

</details>

### CLF-3008 · direct · Global infrastructure

Which of the following are valid considerations when choosing an AWS Region? (Select TWO.)

- **A.** Latency to end users
- **B.** The number of IAM users in the account
- **C.** Pricing of services in the Region
- **D.** The colour of the console theme
- **E.** The AWS account's root email address

<details><summary>Show answer</summary>

**Answer: A, C**

Choose a Region by compliance, latency, service availability and pricing. IAM is global.

</details>

### CLF-3009 · direct · Global infrastructure

Which statement about AWS Regions is TRUE?

- **A.** Regions share Availability Zones with neighbouring Regions
- **B.** All Regions offer exactly the same services
- **C.** An edge location is a type of Region
- **D.** Data stored in a Region does not leave it unless the customer moves or replicates it

<details><summary>Show answer</summary>

**Answer: D**

Regions are isolated, and AWS doesn't move customer data out of a Region without the customer's action. Service availability varies.

</details>

### CLF-3010 · direct · Global infrastructure

Which AWS service category includes Amazon CloudFront and Amazon Route 53?

- **A.** Storage
- **B.** Machine learning
- **C.** Networking and content delivery
- **D.** Compute

<details><summary>Show answer</summary>

**Answer: C**

CloudFront (CDN) and Route 53 (DNS) are networking and content delivery services.

</details>

## Medium hard

### CLF-3011 · tricky · Global infrastructure

Which statement about Availability Zones is FALSE?

- **A.** AZs in a Region are connected by low-latency links
- **B.** Deploying across AZs improves fault tolerance
- **C.** An Availability Zone is always exactly one data centre
- **D.** AZs are physically separated from each other

<details><summary>Show answer</summary>

**Answer: C**

An AZ can contain one or more data centres, so 'always exactly one' is false.

</details>

### CLF-3012 · scenario · Global infrastructure

A company's users are mainly in India, and Indian regulations require that their personal data stays in the country. Another Region outside India is 10% cheaper. Which Region should the company choose?

- **A.** The Region with the most services worldwide
- **B.** An AWS Region in India, such as Mumbai (ap-south-1)
- **C.** Any Region, because data residency doesn't apply to the cloud
- **D.** The cheaper Region outside India

<details><summary>Show answer</summary>

**Answer: B**

Compliance comes before price. The data must stay in India, so an Indian Region is required.

</details>

### CLF-3013 · tricky · Global infrastructure

A company wants to recover if an entire AWS Region becomes unavailable. Which approach is required?

- **A.** Use a larger EC2 instance type
- **B.** Use more edge locations
- **C.** Deploy across three Availability Zones in the same Region
- **D.** Replicate data and resources to a second AWS Region

<details><summary>Show answer</summary>

**Answer: D**

Multiple AZs protect against data centre failures. Only a second Region protects against a full Region outage.

</details>

### CLF-3014 · direct · Global infrastructure

Which AWS services run at edge locations? (Select TWO.)

- **A.** Amazon Route 53
- **B.** Amazon RDS
- **C.** Amazon CloudFront
- **D.** Amazon EBS
- **E.** AWS Elastic Beanstalk

<details><summary>Show answer</summary>

**Answer: A, C**

CloudFront and Route 53 (also AWS Shield and Global Accelerator) use edge locations.

</details>

### CLF-3015 · scenario · Global infrastructure

A company needs AWS infrastructure and services to run inside its own on-premises data centre with the same APIs used in the cloud. Which offering should it use?

- **A.** AWS Local Zones
- **B.** Amazon CloudFront
- **C.** AWS Wavelength
- **D.** AWS Outposts

<details><summary>Show answer</summary>

**Answer: D**

Outposts brings AWS-managed infrastructure into the customer's own facility.

</details>

## Hard

### CLF-3016 · tricky · Global infrastructure

A solutions engineer proposes running the company's EC2 web servers directly in CloudFront edge locations to reduce latency. Why is this incorrect?

- **A.** CloudFront can't be used with web servers
- **B.** Edge locations are only in us-east-1
- **C.** Edge locations cache and deliver content but do not run customers' EC2 instances
- **D.** EC2 instances can only run in Local Zones

<details><summary>Show answer</summary>

**Answer: C**

EC2 runs in Regions (and Local Zones/Outposts). Edge locations cache content in front of an origin such as EC2 or S3.

</details>

### CLF-3017 · calculation · Global infrastructure

An application needs at least 4 running EC2 instances even if one Availability Zone fails. The instances are spread evenly across 2 AZs. What is the MINIMUM total number of instances?

- **A.** 2
- **B.** 4
- **C.** 6
- **D.** 8

<details><summary>Show answer</summary>

**Answer: D**

If one of the 2 AZs fails, the other must hold all 4 instances. So each AZ needs 4, giving 8 in total.

</details>

### CLF-3018 · calculation · Global infrastructure

An application needs at least 6 running instances even if one of 3 Availability Zones fails. Instances are spread evenly. What is the MINIMUM total number of instances?

- **A.** 9
- **B.** 18
- **C.** 6
- **D.** 12

<details><summary>Show answer</summary>

**Answer: A**

After one AZ fails, 2 AZs must hold 6 instances, so 3 per AZ. That's 3 × 3 = 9 in total.

</details>

### CLF-3019 · scenario · Global infrastructure

A company needs a service that is available in only some AWS Regions. Its users are in Europe, and two EU Regions meet its compliance rules, but only one offers the service. What should decide the Region?

- **A.** Always us-east-1
- **B.** The lower price of the other Region
- **C.** The Region closest to the company's headquarters regardless of service
- **D.** Service availability: choose the compliant Region that offers the service

<details><summary>Show answer</summary>

**Answer: D**

Once compliance narrows the choice, the required service must actually be available in that Region.

</details>

### CLF-3020 · direct · Global infrastructure

Which TWO statements about AWS global infrastructure are TRUE? (Select TWO.)

- **A.** All AWS services are Regional
- **B.** Local Zones are a type of AWS support plan
- **C.** Edge locations far outnumber AWS Regions
- **D.** Availability Zones can span two Regions
- **E.** Each Region is isolated from other Regions

<details><summary>Show answer</summary>

**Answer: C, E**

There are many more edge locations than Regions, and Regions are isolated. AZs belong to one Region, and some services (IAM, Route 53) are global.

</details>
