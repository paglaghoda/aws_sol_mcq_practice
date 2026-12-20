# Chapter 1: Cloud foundations and global infrastructure

70 questions. Click **Show answer** to check yourself.

## Easy

### C1-001 · direct · session 1

Which cloud service model gives the customer the MOST control over the operating system?

- **A.** Platform as a Service (PaaS)
- **B.** Infrastructure as a Service (IaaS)
- **C.** Function as a Service (FaaS)
- **D.** Software as a Service (SaaS)

<details><summary>Show answer</summary>

**Answer: B**

With IaaS such as Amazon EC2, the customer manages the OS and everything above it. PaaS and SaaS hide the OS from the customer.

</details>

### C1-002 · direct · session 1

Amazon EC2 is an example of which cloud service model?

- **A.** IaaS
- **B.** SaaS
- **C.** PaaS
- **D.** On-premises

<details><summary>Show answer</summary>

**Answer: A**

EC2 provides virtual servers where you manage the OS, so it is Infrastructure as a Service.

</details>

### C1-003 · direct · session 1

AWS Elastic Beanstalk is BEST described as which service model?

- **A.** PaaS
- **B.** IaaS
- **C.** Hybrid deployment
- **D.** SaaS

<details><summary>Show answer</summary>

**Answer: A**

Elastic Beanstalk provisions and manages the platform (EC2, load balancer, scaling) so you only upload code: Platform as a Service.

</details>

### C1-004 · direct · session 1

Which of these is one of the six advantages of cloud computing?

- **A.** Lock in to fixed capacity
- **B.** Stop guessing capacity
- **C.** Pay large upfront hardware costs
- **D.** Manage your own data centres

<details><summary>Show answer</summary>

**Answer: B**

The six advantages are: trade capex for variable expense, economies of scale, stop guessing capacity, speed and agility, stop spending money on data centres, and go global in minutes.

</details>

### C1-005 · direct · session 1

Trading capital expense for variable expense means a company:

- **A.** Pays only for the IT resources it consumes
- **B.** Signs a fixed monthly contract regardless of usage
- **C.** Buys servers upfront for five years
- **D.** Depreciates hardware over time

<details><summary>Show answer</summary>

**Answer: A**

Cloud converts large upfront (capital) purchases into pay-as-you-go (variable/operational) spending.

</details>

### C1-006 · direct · session 1

A company runs some workloads on premises and connects them to workloads in AWS. Which deployment model is this?

- **A.** On-premises (private cloud)
- **B.** Hybrid
- **C.** Cloud (all-in)
- **D.** Multi-Region

<details><summary>Show answer</summary>

**Answer: B**

Hybrid deployment connects on-premises infrastructure with cloud resources, for example through VPN or Direct Connect.

</details>

### C1-007 · direct · session 1

Which tool lets you manage AWS services by running scripted commands from a terminal?

- **A.** AWS Well-Architected Tool
- **B.** AWS Command Line Interface (CLI)
- **C.** AWS Management Console
- **D.** AWS Marketplace

<details><summary>Show answer</summary>

**Answer: B**

The AWS CLI is a command-line tool for scripting AWS API calls. The Console is a web interface.

</details>

### C1-008 · direct · session 1

A developer wants to call AWS services from inside a Python application. What should they use?

- **A.** AWS CloudShell only
- **B.** An AWS SDK (boto3)
- **C.** AWS Artifact
- **D.** The AWS Management Console

<details><summary>Show answer</summary>

**Answer: B**

AWS SDKs give language-specific libraries (boto3 for Python) that call the same AWS APIs from application code.

</details>

### C1-009 · direct · session 1

How many questions are in the SAA-C03 exam, including unscored ones?

- **A.** 50
- **B.** 65
- **C.** 100
- **D.** 75

<details><summary>Show answer</summary>

**Answer: B**

SAA-C03 has 65 questions: 50 scored and 15 unscored.

</details>

### C1-010 · direct · session 1

Which SAA-C03 domain carries the highest weight?

- **A.** Design High-Performing Architectures
- **B.** Design Cost-Optimized Architectures
- **C.** Design Resilient Architectures
- **D.** Design Secure Architectures

<details><summary>Show answer</summary>

**Answer: D**

Secure architectures is 30%, resilient 26%, high-performing 24% and cost-optimised 20%.

</details>

### C1-011 · direct · session 1

Which AWS service is an object storage service?

- **A.** Amazon EC2
- **B.** Amazon VPC
- **C.** Amazon S3
- **D.** Amazon EBS

<details><summary>Show answer</summary>

**Answer: C**

S3 stores objects in buckets. EBS is block storage, EC2 is compute and VPC is networking.

</details>

### C1-012 · direct · session 1

Which statement about the AWS Management Console, CLI and SDKs is TRUE?

- **A.** The CLI does not need credentials
- **B.** SDKs work only inside EC2
- **C.** All three call the same underlying AWS APIs
- **D.** Only the Console can create IAM users

<details><summary>Show answer</summary>

**Answer: C**

Every access method sends authenticated requests to the same AWS service APIs.

</details>

### C1-031 · direct · session 2

What is an AWS Availability Zone?

- **A.** A single server rack
- **B.** A CloudFront cache location
- **C.** One or more discrete data centres with redundant power and networking within a Region
- **D.** A geographic area containing several Regions

<details><summary>Show answer</summary>

**Answer: C**

An AZ is one or more data centres with independent power, cooling and networking, connected to other AZs in the Region by low-latency links.

</details>

### C1-032 · direct · session 2

What is the minimum number of Availability Zones in a newly launched AWS Region?

- **A.** 1
- **B.** 6
- **C.** 2
- **D.** 3

<details><summary>Show answer</summary>

**Answer: D**

AWS designs new Regions with at least three AZs.

</details>

### C1-033 · direct · session 2

Which AWS infrastructure component is used by Amazon CloudFront to cache content close to users?

- **A.** AWS Outposts
- **B.** Edge locations (points of presence)
- **C.** Local Zones
- **D.** Availability Zones

<details><summary>Show answer</summary>

**Answer: B**

CloudFront serves cached content from its worldwide network of edge locations / PoPs.

</details>

### C1-034 · direct · session 2

Which AWS offering runs AWS infrastructure and services in a customer's own data centre?

- **A.** AWS Wavelength
- **B.** AWS Outposts
- **C.** AWS Local Zones
- **D.** Amazon CloudFront

<details><summary>Show answer</summary>

**Answer: B**

Outposts are AWS-managed racks installed on premises, giving the same AWS APIs locally.

</details>

### C1-035 · direct · session 2

Which offering places AWS compute and storage close to large population centres for single-digit millisecond latency?

- **A.** AWS Outposts
- **B.** AWS Organizations
- **C.** AWS Local Zones
- **D.** Edge locations

<details><summary>Show answer</summary>

**Answer: C**

Local Zones extend a Region into a metro area for ultra-low-latency applications.

</details>

### C1-036 · direct · session 2

AWS Wavelength embeds AWS compute inside:

- **A.** Customer data centres
- **B.** 5G telecommunications networks
- **C.** Other Regions
- **D.** CloudFront edge locations

<details><summary>Show answer</summary>

**Answer: B**

Wavelength Zones sit inside carriers' 5G networks for ultra-low latency to mobile devices.

</details>

### C1-037 · direct · session 2

What is the Region code for Asia Pacific (Mumbai)?

- **A.** in-west-1
- **B.** ap-northeast-1
- **C.** ap-southeast-1
- **D.** ap-south-1

<details><summary>Show answer</summary>

**Answer: D**

Mumbai is ap-south-1. ap-southeast-1 is Singapore and ap-northeast-1 is Tokyo.

</details>

### C1-038 · direct · session 2

By default, does data stored in an AWS Region leave that Region?

- **A.** Only for EBS volumes
- **B.** No, not unless you explicitly copy or replicate it
- **C.** Yes, AWS copies all data to every Region
- **D.** Yes, to the nearest Region for backup

<details><summary>Show answer</summary>

**Answer: B**

AWS doesn't move customer data out of a Region unless you configure it, which supports data residency requirements.

</details>

### C1-039 · direct · session 2

Which factor should usually be considered FIRST when choosing an AWS Region?

- **A.** The number of edge locations worldwide
- **B.** The colour of the console
- **C.** Compliance and data residency requirements
- **D.** The Region's launch date

<details><summary>Show answer</summary>

**Answer: C**

If laws require data to stay in a country, that decides the Region before latency, service availability or price.

</details>

### C1-040 · direct · session 2

Which TWO factors are commonly used to choose an AWS Region? (Choose TWO.)

- **A.** Latency to end users
- **B.** Pricing in that Region
- **C.** The S3 bucket name
- **D.** The number of IAM users
- **E.** The customer's account ID

<details><summary>Show answer</summary>

**Answer: A, B**

Choose by Compliance, Latency, Availability of services and Pricing (CLAP).

</details>

### C1-041 · direct · session 2

Which service provides two static anycast IP addresses and routes traffic over the AWS global network?

- **A.** AWS Global Accelerator
- **B.** Amazon Route 53
- **C.** Elastic Load Balancing
- **D.** Amazon CloudFront

<details><summary>Show answer</summary>

**Answer: A**

Global Accelerator gives two static anycast IPs and sends TCP/UDP traffic over AWS's network to the best endpoint.

</details>

## Medium

### C1-013 · scenario · session 1

A start-up expects unpredictable traffic and does not want to over-buy servers before launch. Which cloud advantage addresses this MOST directly?

- **A.** Stop spending money running data centres
- **B.** Benefit from massive economies of scale
- **C.** Stop guessing capacity
- **D.** Go global in minutes

<details><summary>Show answer</summary>

**Answer: C**

Elastic capacity lets the start-up scale up and down with actual demand instead of predicting peak capacity upfront.

</details>

### C1-014 · scenario · session 1

A retailer wants to open a new storefront for customers in Europe and Asia within a week. Which cloud advantage is MOST relevant?

- **A.** Benefit from economies of scale
- **B.** Stop guessing capacity
- **C.** Trade fixed expense for variable expense
- **D.** Go global in minutes

<details><summary>Show answer</summary>

**Answer: D**

Deploying to multiple AWS Regions worldwide in minutes is the 'go global in minutes' advantage.

</details>

### C1-015 · tricky · session 1

A question asks for the solution with the LEAST operational overhead. Two options both meet the functional requirement: one runs on self-managed EC2 instances, the other uses a fully managed service. Which should you usually choose?

- **A.** The fully managed service
- **B.** Whichever is cheaper per hour, ignoring management effort
- **C.** Either, because both meet the requirement
- **D.** The EC2-based solution, because it offers more control

<details><summary>Show answer</summary>

**Answer: A**

'Least operational overhead' points to managed or serverless services that remove patching, scaling and server administration.

</details>

### C1-016 · tricky · session 1

A scenario asks for high availability for a web tier but says nothing about Region-level disasters. Which design is MOST likely the expected answer?

- **A.** Instances in one AZ with an Elastic IP
- **B.** A single larger instance with detailed monitoring
- **C.** Instances across multiple Availability Zones behind a load balancer
- **D.** Active-active deployment across three Regions

<details><summary>Show answer</summary>

**Answer: C**

High availability within a Region is achieved with multiple AZs. Multi-Region is for disaster recovery and adds cost the question didn't ask for.

</details>

### C1-017 · scenario · session 1

A company's order service crashes when traffic spikes because the backend cannot keep up. The company wants to buffer requests so none are lost. Which approach BEST fits?

- **A.** Place an Amazon SQS queue between the front end and the backend
- **B.** Add an Elastic IP to the backend
- **C.** Move the backend to a Local Zone
- **D.** Increase the instance size of the backend

<details><summary>Show answer</summary>

**Answer: A**

A queue decouples the tiers: requests wait safely in SQS until the backend can process them.

</details>

### C1-018 · direct · session 1

Which AWS service model split is correct for the customer's responsibilities?

- **A.** IaaS: only data; PaaS: OS; SaaS: hardware
- **B.** All models: customer manages hardware
- **C.** IaaS: OS and above; PaaS: application and data; SaaS: mainly data and access
- **D.** IaaS: hardware; PaaS: network; SaaS: OS

<details><summary>Show answer</summary>

**Answer: C**

The further up the stack (IaaS → PaaS → SaaS), the less the customer manages.

</details>

### C1-019 · scenario · session 1

A café owner wants a website running quickly but has no experience configuring servers, load balancers or scaling. Which AWS option requires the LEAST infrastructure design?

- **A.** Amazon EC2 with a self-installed web server
- **B.** AWS Elastic Beanstalk
- **C.** AWS Outposts
- **D.** Amazon EKS

<details><summary>Show answer</summary>

**Answer: B**

Elastic Beanstalk creates the EC2 instances, load balancer and Auto Scaling for you from just your code.

</details>

### C1-020 · tricky · session 1

Which phrase in a question MOST strongly suggests the answer should involve another AWS Region?

- **A.** The application must survive the failure of a single data centre
- **B.** The database must fail over automatically within the Region
- **C.** Latency for users in one city must be reduced
- **D.** The application must keep running if an entire Region becomes unavailable

<details><summary>Show answer</summary>

**Answer: D**

Only a Region-wide failure requires a second Region. Data-centre failure is handled by multiple AZs.

</details>

### C1-021 · direct · session 1

Which TWO are valid ways to authenticate AWS CLI requests? (Choose TWO.)

- **A.** An Elastic IP address
- **B.** The root user's console password typed per command
- **C.** Access keys for an IAM user
- **D.** A security group ID
- **E.** Temporary credentials from an assumed IAM role

<details><summary>Show answer</summary>

**Answer: C, E**

The CLI signs requests with access keys, either long-term (IAM user) or temporary (role/STS). Console passwords, IPs and SGs are not CLI credentials.

</details>

### C1-022 · scenario · session 1

A company runs a nightly report that needs 200 servers for 2 hours and none for the rest of the day. Which cloud characteristic BEST reduces cost?

- **A.** Elasticity: pay only for the 2 hours of capacity used
- **B.** Global reach through edge locations
- **C.** Economies of scale through Reserved Instances
- **D.** Multi-AZ deployment

<details><summary>Show answer</summary>

**Answer: A**

Elastic, pay-as-you-go capacity means paying for 200 servers for 2 hours, not owning 200 idle servers all day.

</details>

### C1-023 · direct · session 1

In the AWS Academy café labs, what is the overall architectural goal as the labs progress?

- **A.** Replace every service with Lambda functions
- **B.** Evolve a single-server website into a secure, highly available, multi-tier application
- **C.** Run the café on one large Dedicated Host
- **D.** Move the café website from AWS back on premises

<details><summary>Show answer</summary>

**Answer: B**

Each lab adds a Well-Architected improvement until the café is secure, scalable and highly available.

</details>

### C1-042 · scenario · session 2

A company serves images and videos to users worldwide and wants to reduce latency and load on its origin servers. Which service BEST meets this need?

- **A.** AWS Outposts
- **B.** AWS Local Zones
- **C.** Amazon CloudFront
- **D.** AWS Global Accelerator

<details><summary>Show answer</summary>

**Answer: C**

CloudFront caches HTTP content at edge locations close to users, reducing latency and origin load.

</details>

### C1-043 · scenario · session 2

A multiplayer game uses UDP and needs fast failover between Regions and fixed IP addresses for clients. Which service should be used?

- **A.** Amazon S3 Transfer Acceleration
- **B.** AWS Global Accelerator
- **C.** Amazon CloudFront
- **D.** Route 53 simple routing

<details><summary>Show answer</summary>

**Answer: B**

Global Accelerator supports TCP and UDP, gives static IPs and fails over between Regional endpoints quickly. CloudFront is for HTTP(S) content.

</details>

### C1-044 · scenario · session 2

A bank must keep all customer data within Germany by law. Its users are spread across Europe. Which Region choice is correct?

- **A.** The Region with the lowest price in Europe
- **B.** Europe (Frankfurt) eu-central-1, even if another Region has lower latency for some users
- **C.** Europe (Ireland) because it is the oldest EU Region
- **D.** Any EU Region, because the EU is one jurisdiction

<details><summary>Show answer</summary>

**Answer: B**

Compliance comes first: the data must be stored in Germany, so the Frankfurt Region is required.

</details>

### C1-045 · scenario · session 2

A media company in Los Angeles needs single-digit millisecond latency for video editing workstations running on AWS. The nearest Region adds too much latency. Which option fits BEST?

- **A.** A multi-Region active-active deployment
- **B.** AWS Outposts in another Region
- **C.** AWS Local Zones in Los Angeles
- **D.** CloudFront edge caching

<details><summary>Show answer</summary>

**Answer: C**

Local Zones put compute in specific metro areas (Los Angeles was the first) for single-digit ms latency.

</details>

### C1-046 · scenario · session 2

A hospital needs to run workloads with AWS APIs but regulations require the data to stay in its own building. Which option should it use?

- **A.** AWS Outposts
- **B.** Amazon CloudFront
- **C.** AWS Local Zones
- **D.** AWS Wavelength

<details><summary>Show answer</summary>

**Answer: A**

Outposts runs AWS infrastructure on premises, so data stays in the customer's facility while still using AWS APIs.

</details>

### C1-047 · tricky · session 2

An application must remain available if one data centre fails. Which is the MOST cost-effective design?

- **A.** Deploy across two or more AZs in one Region
- **B.** Deploy on Outposts
- **C.** Deploy in a single AZ with larger instances
- **D.** Deploy across two Regions in active-active

<details><summary>Show answer</summary>

**Answer: A**

A data-centre failure is an AZ-level failure. Multi-AZ covers it; multi-Region is over-engineered and more expensive.

</details>

### C1-048 · tricky · session 2

Account A's us-east-1a and account B's us-east-1a are:

- **A.** The same AZ only within AWS Organizations
- **B.** Always the same physical AZ
- **C.** Always different physical AZs
- **D.** Not necessarily the same physical AZ; use AZ IDs such as use1-az1 to compare

<details><summary>Show answer</summary>

**Answer: D**

AWS maps AZ names to physical AZs independently per account. AZ IDs are consistent across accounts.

</details>

### C1-049 · direct · session 2

Which statement about AWS service availability across Regions is TRUE?

- **A.** Global services such as IAM must be enabled per Region
- **B.** Not every AWS service or instance type is available in every Region
- **C.** Every service launches in all Regions on the same day
- **D.** Only S3 varies by Region

<details><summary>Show answer</summary>

**Answer: B**

Service availability differs by Region, so check the Regional services list when choosing a Region.

</details>

### C1-050 · direct · session 2

Which TWO services use AWS edge locations? (Choose TWO.)

- **A.** Amazon CloudFront
- **B.** AWS Outposts
- **C.** Amazon Route 53
- **D.** Amazon EBS
- **E.** Amazon RDS

<details><summary>Show answer</summary>

**Answer: A, C**

CloudFront caching and Route 53 DNS both run at edge locations (as do Global Accelerator and Shield). EBS and RDS run inside Regions.

</details>

### C1-051 · scenario · session 2

A company's API is only reachable over HTTPS and returns mostly dynamic, personalised responses. Users worldwide complain about latency from TCP and TLS handshakes over long distances. The company wants to keep a single Regional deployment. Which service gives the BIGGEST improvement with the least change?

- **A.** Moving to a larger EC2 instance type
- **B.** AWS Outposts in each country
- **C.** AWS Local Zones in every city
- **D.** Amazon CloudFront in front of the API to terminate TLS at the edge and use AWS's network

<details><summary>Show answer</summary>

**Answer: D**

Even uncached dynamic content benefits from CloudFront, because TLS terminates at the nearby edge and traffic rides AWS's backbone. Global Accelerator could also help, but it isn't offered here.

</details>

### C1-052 · calculation · session 2

An application needs 6 running instances at all times, even if one AZ fails. The Region has 3 AZs and instances are spread evenly. What is the MINIMUM total number of instances?

- **A.** 6
- **B.** 18
- **C.** 9
- **D.** 12

<details><summary>Show answer</summary>

**Answer: C**

If one of 3 AZs fails, the other 2 must still hold 6 instances, which means 3 per AZ. With 3 AZs × 3 = 9 instances in total.

</details>

### C1-053 · calculation · session 2

An application needs 4 instances at all times, even if one AZ fails. Using 2 AZs with an even spread, how many instances are needed in total?

- **A.** 6
- **B.** 4
- **C.** 12
- **D.** 8

<details><summary>Show answer</summary>

**Answer: D**

If one of 2 AZs fails, the other alone must run 4 instances, so each AZ needs 4. That's 8 in total.

</details>

### C1-069 · tricky · session 2

Which is NOT a reason to choose one AWS Region over another?

- **A.** Data sovereignty laws
- **B.** Service availability and pricing
- **C.** Latency to customers
- **D.** The name of the IAM users who will use it

<details><summary>Show answer</summary>

**Answer: D**

IAM is global, so user names have nothing to do with Region choice.

</details>

### C1-070 · direct · session 2

Amazon CloudFront content is cached at edge locations. What is the term for the source location CloudFront fetches content from?

- **A.** Origin
- **B.** Endpoint group
- **C.** Mount target
- **D.** Instance profile

<details><summary>Show answer</summary>

**Answer: A**

An origin (for example an S3 bucket or ALB) is where CloudFront gets content when it isn't already cached at the edge.

</details>

## Hard

### C1-024 · tricky · session 1

Two answers both meet every functional requirement. One uses a managed service at slightly higher cost; the other uses EC2 with custom scripts at slightly lower cost. The question asks for the MOST cost-effective solution. Which should you pick?

- **A.** The option with more instances for safety
- **B.** The managed service, because managed is always correct
- **C.** Neither; choose a multi-Region option
- **D.** The lower-cost option, because the constraint is cost

<details><summary>Show answer</summary>

**Answer: D**

Always answer the constraint the question gives. Managed services win 'least overhead' questions, but 'most cost-effective' asks for the cheapest option that meets requirements.

</details>

### C1-025 · scenario · session 1

An application must process uploaded files. Uploads arrive in bursts of thousands per minute, processing takes 30 seconds each, and no upload may be lost. The team has no server administrators. Which design BEST meets the requirements?

- **A.** Process uploads synchronously on a single large EC2 instance
- **B.** Send uploads directly to an Auto Scaling group with no queue
- **C.** Store uploads in S3, send event notifications to SQS, and process with Lambda
- **D.** Store uploads on an EBS volume and process with a cron job

<details><summary>Show answer</summary>

**Answer: C**

S3 is durable, SQS buffers bursts so nothing is lost, and Lambda removes server administration. The other options lose work under spikes or need server management.

</details>

### C1-026 · scenario · session 1

A company must reduce costs for a workload that runs at a steady, predictable load 24/7 for the next three years, while keeping operational effort unchanged. Which advantage of cloud computing is being applied when they commit to a usage-based discount?

- **A.** Go global in minutes
- **B.** Benefit from massive economies of scale
- **C.** Stop guessing capacity
- **D.** Increase speed and agility

<details><summary>Show answer</summary>

**Answer: B**

Commitment discounts (Savings Plans and RIs) pass on AWS's scale-based pricing. Steady load means capacity is already known, so 'stop guessing capacity' isn't the driver.

</details>

### C1-027 · tricky · session 1

A question says: 'The solution must be serverless and highly available.' Which option should be eliminated FIRST?

- **A.** AWS Lambda with Amazon API Gateway
- **B.** Two EC2 instances in different AZs behind an ALB
- **C.** Amazon S3 static hosting behind CloudFront
- **D.** AWS Fargate tasks in two AZs

<details><summary>Show answer</summary>

**Answer: B**

The word 'serverless' eliminates any EC2-instance-based answer immediately, even if it is highly available. Lambda, S3 and Fargate are all serverless.

</details>

### C1-028 · scenario · session 1

A company's IT team is moving a legacy application to AWS without code changes because of a tight deadline. Later they plan to modernise it. For the FIRST phase, which service is the BEST fit?

- **A.** AWS Lambda
- **B.** Amazon EC2 (lift and shift)
- **C.** Amazon ECS on Fargate
- **D.** Amazon S3 static website hosting

<details><summary>Show answer</summary>

**Answer: B**

'Without code changes' plus a deadline points to rehosting on EC2. Lambda, containers and S3 hosting all need refactoring.

</details>

### C1-029 · direct · session 1

Which TWO statements about the SAA-C03 exam format are TRUE? (Choose TWO.)

- **A.** There is a hands-on lab section
- **B.** Some questions require selecting more than one answer
- **C.** The passing score is 650 out of 1000
- **D.** Unscored questions are mixed in and not identified
- **E.** Each domain has the same weight

<details><summary>Show answer</summary>

**Answer: B, D**

SAA-C03 has multiple-choice and multiple-response questions, and 15 unidentified unscored items. Domains are weighted 30/26/24/20, and the pass mark is 720.

</details>

### C1-030 · calculation · session 1

A company buys 20 servers at $6,000 each for a 3-year life and pays $500 per server per year for power and space. A comparable cloud setup costs $0.35 per server-hour, but servers only need to run 12 hours per day. Over 3 years, which is cheaper and by roughly how much? (Use 365 days/year.)

- **A.** They cost about the same
- **B.** Cloud, by about $30,000
- **C.** On-premises, by about $58,000
- **D.** Cloud, by about $58,000

<details><summary>Show answer</summary>

**Answer: D**

On-premises: 20 × $6,000 = $120,000, plus 20 × $500 × 3 = $30,000, total $150,000. Cloud: 20 × $0.35 × 12 h × 365 × 3 = $91,980. The cloud is cheaper by about $58,000, because you only pay for the hours the servers run.

</details>

### C1-054 · calculation · session 2

An application needs 12 instances at all times and must survive the loss of one AZ. Which deployment uses the FEWEST total instances?

- **A.** 2 AZs with 12 instances each (24 total)
- **B.** 3 AZs with 6 instances each (18 total)
- **C.** 1 AZ with 12 instances
- **D.** 4 AZs with 4 instances each (16 total)

<details><summary>Show answer</summary>

**Answer: D**

With N AZs, each needs 12/(N−1) instances: 2 AZs → 24, 3 AZs → 18, 4 AZs → 16. More AZs means less spare capacity. One AZ can't survive an AZ failure at all.

</details>

### C1-055 · scenario · session 2

A company runs a latency-sensitive application in us-east-1. It must survive a full Region outage with an RTO of a few hours, and keep costs low during normal operation. Which approach fits BEST?

- **A.** Back up data and AMIs to a second Region and restore there when needed (backup and restore / pilot light)
- **B.** Run full production capacity active-active in two Regions
- **C.** Use CloudFront to cache the entire application
- **D.** Deploy across three AZs in us-east-1 only

<details><summary>Show answer</summary>

**Answer: A**

Surviving a Region outage needs a second Region. An RTO of hours with low cost points to backup-and-restore or pilot light, not expensive active-active. Multi-AZ alone can't survive a Region outage.

</details>

### C1-056 · tricky · session 2

A question requires 'the LOWEST latency for users in a single city' and 'data must remain on the customer's premises'. Which option satisfies BOTH?

- **A.** AWS Outposts installed in the customer's facility in that city
- **B.** AWS Global Accelerator
- **C.** AWS Local Zones
- **D.** Amazon CloudFront

<details><summary>Show answer</summary>

**Answer: A**

Only Outposts keeps data on the customer's premises. Local Zones are AWS facilities, not customer premises.

</details>

### C1-057 · scenario · session 2

A global e-commerce site serves static assets from S3 in one Region and a dynamic checkout API from ALBs in two Regions. The company wants static IPs for firewall allow-listing by enterprise customers, and automatic failover of the API between Regions within seconds. Which combination is BEST?

- **A.** Elastic IPs on each ALB
- **B.** CloudFront for static assets and Global Accelerator in front of the two ALBs
- **C.** Global Accelerator for static assets and S3 Transfer Acceleration for the API
- **D.** Route 53 for static assets and CloudFront for the API

<details><summary>Show answer</summary>

**Answer: B**

CloudFront caches static content best. Global Accelerator gives fixed anycast IPs and fast health-based failover between Regional endpoints. ALBs can't have Elastic IPs.

</details>

### C1-058 · tricky · session 2

Which statement about Regions and AZs is FALSE?

- **A.** AZs in a Region are connected with low-latency links
- **B.** An Availability Zone can span multiple Regions
- **C.** An AZ can contain more than one data centre
- **D.** Each Region is isolated from other Regions

<details><summary>Show answer</summary>

**Answer: B**

AZs always belong to exactly one Region. All the other statements are true.

</details>

### C1-059 · scenario · session 2

A gaming company wants to reduce latency for mobile players on 5G networks in specific cities to under 10 ms for an edge game server. Which option is MOST appropriate?

- **A.** AWS Wavelength Zones
- **B.** AWS Outposts
- **C.** Amazon CloudFront
- **D.** Multi-AZ deployment

<details><summary>Show answer</summary>

**Answer: A**

Wavelength places compute inside 5G carrier networks, so traffic from mobile devices doesn't leave the carrier network.

</details>

### C1-060 · scenario · session 2

A company plans to launch a new service. Users are mostly in India. Data residency rules allow storage anywhere in India. The required managed service is available in ap-south-1 but not yet in ap-south-2. Which Region should be chosen?

- **A.** ap-southeast-1 (Singapore) for lower prices
- **B.** ap-south-2 (Hyderabad), and wait for the service
- **C.** us-east-1 because it has the most services
- **D.** ap-south-1 (Mumbai)

<details><summary>Show answer</summary>

**Answer: D**

Compliance allows both Indian Regions, latency is similar, and service availability decides it: Mumbai has the service.

</details>

### C1-061 · tricky · session 2

A company wants its DNS queries answered with the lowest latency worldwide and highly available DNS. Where are Route 53 DNS queries answered from?

- **A.** The customer's VPC only
- **B.** AWS edge locations worldwide
- **C.** Only the Region where the hosted zone was created
- **D.** A single AZ chosen at creation

<details><summary>Show answer</summary>

**Answer: B**

Route 53 is a global service answering from edge locations. Hosted zones are not tied to a Region.

</details>

### C1-062 · direct · session 2

Which TWO statements correctly compare CloudFront and Global Accelerator? (Choose TWO.)

- **A.** Global Accelerator stores copies of S3 objects at the edge
- **B.** Both services only work within one Region
- **C.** CloudFront provides two static anycast IP addresses
- **D.** Global Accelerator supports non-HTTP protocols such as UDP
- **E.** CloudFront can cache content; Global Accelerator does not cache

<details><summary>Show answer</summary>

**Answer: D, E**

CloudFront caches HTTP(S) content. Global Accelerator proxies TCP/UDP to Regional endpoints with static IPs and caches nothing.

</details>

### C1-063 · calculation · session 2

A company copies 4 TB of data from us-east-1 to eu-west-1 each month. Assume inter-Region transfer costs $0.02 per GB and 1 TB = 1,024 GB. What is the monthly data transfer cost?

- **A.** About $820
- **B.** $0, because transfer between Regions is free
- **C.** About $82
- **D.** About $8

<details><summary>Show answer</summary>

**Answer: C**

4 × 1,024 GB = 4,096 GB × $0.02 = $81.92 per month. Data transfer between Regions is not free.

</details>

### C1-064 · tricky · session 2

A solutions architect says, 'To make this highly available, put the application in two Regions.' The requirement only says the app must tolerate infrastructure failure inside one Region at minimum cost. What is the BEST response?

- **A.** Use Local Zones in place of AZs
- **B.** Use a single AZ with automatic instance recovery
- **C.** Use multiple AZs in one Region; multi-Region adds cost and complexity not required
- **D.** Agree; multi-Region is always required for HA

<details><summary>Show answer</summary>

**Answer: C**

Within-Region failures (an AZ or data centre) are handled by Multi-AZ, which is cheaper. Multi-Region is for Region-level DR.

</details>

### C1-065 · scenario · session 2

A company needs to show auditors exactly which physical AZs its workloads use across five AWS accounts so it can prove spread across facilities. What should it compare?

- **A.** Subnet CIDR ranges
- **B.** Region names only
- **C.** AZ names (for example us-east-1a)
- **D.** AZ IDs (for example use1-az1, use1-az2)

<details><summary>Show answer</summary>

**Answer: D**

AZ names map differently in each account. AZ IDs identify the same physical location across accounts.

</details>

### C1-066 · tricky · session 2

An exam option says: 'Use Amazon CloudFront to cache the MySQL database close to users.' Why is this wrong?

- **A.** CloudFront only works in us-east-1
- **B.** CloudFront requires Outposts
- **C.** CloudFront caches HTTP(S) web content, not database connections
- **D.** CloudFront can't be used with S3

<details><summary>Show answer</summary>

**Answer: C**

CloudFront is a CDN for web content. Database read latency is solved with read replicas or ElastiCache, not CloudFront.

</details>

### C1-067 · scenario · session 2

A company runs a stateless web app in one Region across 3 AZs. Management now wants the app to keep serving users if the whole Region fails, with recovery in under a minute and no data loss for user sessions, which are stored in a database. Which design BEST meets this?

- **A.** Run active-active in two Regions with a globally replicated database and health-checked routing
- **B.** Take nightly snapshots and copy them to another Region
- **C.** Add a fourth AZ in the same Region
- **D.** Put CloudFront in front of the single-Region deployment

<details><summary>Show answer</summary>

**Answer: A**

Sub-minute recovery from a Region failure with no data loss needs both Regions live (active-active) and continuously replicated data. Snapshots are slow and lose data; more AZs don't survive a Region outage.

</details>

### C1-068 · direct · session 2

Which TWO statements about the AWS Global Infrastructure map demo are correct? (Choose TWO.)

- **A.** It shows that edge locations far outnumber Regions
- **B.** It lists the IAM users in each Region
- **C.** It shows both launched Regions and announced (planned) Regions
- **D.** It shows each customer's EC2 instances
- **E.** It lets you move a workload between Regions

<details><summary>Show answer</summary>

**Answer: A, C**

The public map shows Regions (current and planned), AZ counts and the edge network. It has no account-specific data or controls.

</details>
