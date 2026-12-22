# Chapter 4: Compute: EC2, Beanstalk and Lambda

45 questions. Click **Show answer** to check yourself.

## Easy

### CLF-4001 · direct · Compute and launching EC2

Which AWS service provides resizable virtual servers in the cloud?

- **A.** Amazon EC2
- **B.** Amazon RDS
- **C.** Amazon S3
- **D.** AWS Lambda

<details><summary>Show answer</summary>

**Answer: A**

Amazon Elastic Compute Cloud (EC2) provides virtual servers (instances).

</details>

### CLF-4002 · direct · Compute and launching EC2

What is an Amazon Machine Image (AMI)?

- **A.** A firewall for EC2 instances
- **B.** A template that contains the operating system and software used to launch an EC2 instance
- **C.** A backup of an S3 bucket
- **D.** A type of EBS volume

<details><summary>Show answer</summary>

**Answer: B**

An AMI includes the OS, software, launch permissions and block device mapping.

</details>

### CLF-4003 · direct · Compute and launching EC2

Which feature acts as a virtual firewall that controls inbound and outbound traffic for an EC2 instance?

- **A.** Instance profile
- **B.** Key pair
- **C.** AMI
- **D.** Security group

<details><summary>Show answer</summary>

**Answer: D**

Security groups are stateful virtual firewalls at the instance level.

</details>

### CLF-4004 · direct · Compute and launching EC2

Which AWS service provides simple virtual private servers with a predictable monthly price, aimed at small projects?

- **A.** Amazon Lightsail
- **B.** Amazon EC2 Dedicated Hosts
- **C.** AWS Batch
- **D.** Amazon EKS

<details><summary>Show answer</summary>

**Answer: A**

Lightsail bundles compute, storage and networking for a fixed monthly price.

</details>

### CLF-4016 · direct · Instance families and pricing

Which EC2 purchasing option offers the largest discount but can be interrupted by AWS with a two-minute warning?

- **A.** On-Demand Instances
- **B.** Reserved Instances
- **C.** Dedicated Hosts
- **D.** Spot Instances

<details><summary>Show answer</summary>

**Answer: D**

Spot Instances use spare capacity at up to 90% off, but AWS can reclaim them.

</details>

### CLF-4017 · direct · Instance families and pricing

Which EC2 instance family is optimised for compute-intensive workloads such as batch processing and media transcoding?

- **A.** General purpose (T)
- **B.** Storage optimised (I)
- **C.** Memory optimised (R)
- **D.** Compute optimised (C)

<details><summary>Show answer</summary>

**Answer: D**

C instances have a high ratio of CPU to memory.

</details>

### CLF-4018 · direct · Instance families and pricing

Which purchasing option requires no upfront commitment and is billed only for the compute time used?

- **A.** Dedicated Hosts with a 3-year term
- **B.** Savings Plans
- **C.** On-Demand Instances
- **D.** Reserved Instances

<details><summary>Show answer</summary>

**Answer: C**

On-Demand is pay-as-you-go with no long-term commitment.

</details>

### CLF-4019 · direct · Instance families and pricing

Which EC2 instance family is BEST for machine learning model training that needs GPUs?

- **A.** General purpose (M)
- **B.** Memory optimised (R)
- **C.** Accelerated computing (P)
- **D.** Compute optimised (C)

<details><summary>Show answer</summary>

**Answer: C**

Accelerated computing instances such as P use GPUs for ML training.

</details>

### CLF-4031 · direct · Elastic Beanstalk and Lambda

Which AWS service runs code in response to events without provisioning or managing servers?

- **A.** Amazon EC2
- **B.** Amazon Lightsail
- **C.** AWS Outposts
- **D.** AWS Lambda

<details><summary>Show answer</summary>

**Answer: D**

Lambda is serverless compute triggered by events such as S3 uploads or API calls.

</details>

### CLF-4032 · direct · Elastic Beanstalk and Lambda

What is the maximum execution time for a single AWS Lambda function invocation?

- **A.** 15 minutes
- **B.** 1 hour
- **C.** 24 hours
- **D.** 5 minutes

<details><summary>Show answer</summary>

**Answer: A**

A Lambda invocation can run for up to 15 minutes.

</details>

### CLF-4033 · direct · Elastic Beanstalk and Lambda

What does AWS charge for AWS Elastic Beanstalk itself?

- **A.** Nothing; you pay only for the AWS resources it creates
- **B.** A per-deployment fee
- **C.** A percentage of the EC2 cost
- **D.** A fixed monthly fee per application

<details><summary>Show answer</summary>

**Answer: A**

Beanstalk has no additional charge. You pay for EC2, load balancers and other resources it provisions.

</details>

## Medium

### CLF-4005 · scenario · Compute and launching EC2

A developer wants an EC2 instance to install and start a web server automatically the first time it boots. Where should the script be placed?

- **A.** The security group
- **B.** Instance metadata tags
- **C.** User data
- **D.** The key pair

<details><summary>Show answer</summary>

**Answer: C**

User data scripts run as root when the instance first launches.

</details>

### CLF-4006 · scenario · Compute and launching EC2

A web server on EC2 is running, but users cannot reach its website. The web service is installed and started. What should be checked FIRST?

- **A.** Whether the security group allows inbound HTTP (port 80) or HTTPS (port 443)
- **B.** Whether the instance is in a placement group
- **C.** Whether the instance has a key pair
- **D.** Whether the AMI is encrypted

<details><summary>Show answer</summary>

**Answer: A**

Security groups block all inbound traffic by default, so web ports must be allowed.

</details>

### CLF-4007 · direct · Compute and launching EC2

Which statement about security groups is TRUE?

- **A.** They are applied at the subnet level
- **B.** They are stateless and support deny rules
- **C.** By default they allow all inbound traffic
- **D.** They are stateful and support allow rules only

<details><summary>Show answer</summary>

**Answer: D**

Return traffic is automatically allowed (stateful), and only allow rules can be added. By default all inbound is blocked.

</details>

### CLF-4008 · direct · Compute and launching EC2

Which methods can be used to connect to a Linux EC2 instance? (Select TWO.)

- **A.** Amazon CloudFront
- **B.** An SSH client using the instance's key pair
- **C.** AWS Artifact
- **D.** EC2 Instance Connect
- **E.** Amazon S3 Transfer Acceleration

<details><summary>Show answer</summary>

**Answer: B, D**

Linux instances are reached with SSH (or PuTTY on Windows), EC2 Instance Connect or Session Manager.

</details>

### CLF-4020 · scenario · Instance families and pricing

A company runs a web application at a steady load 24 hours a day and plans to keep it for 3 years. Which purchasing option provides the MOST savings compared with On-Demand?

- **A.** Spot Instances
- **B.** On-Demand Instances
- **C.** Reserved Instances or a Savings Plan with a 3-year term
- **D.** Dedicated Instances paid hourly

<details><summary>Show answer</summary>

**Answer: C**

Steady, predictable long-term usage is the case for commitments, which save up to 72%. Spot isn't suitable for an always-on web app.

</details>

### CLF-4021 · scenario · Instance families and pricing

A company must use existing server-bound software licences that are tied to physical CPU sockets. Which EC2 option is required?

- **A.** Spot Instances
- **B.** On-Demand Instances
- **C.** Dedicated Hosts
- **D.** Savings Plans on shared tenancy

<details><summary>Show answer</summary>

**Answer: C**

Dedicated Hosts give visibility of physical sockets and cores for bring-your-own-licence (BYOL).

</details>

### CLF-4022 · scenario · Instance families and pricing

A company wants a recommendation on whether its EC2 instances are over-sized based on actual utilisation. Which AWS service should it use?

- **A.** AWS Artifact
- **B.** AWS Compute Optimizer
- **C.** Amazon Inspector
- **D.** AWS Shield

<details><summary>Show answer</summary>

**Answer: B**

Compute Optimizer analyses usage metrics and recommends right-sized instance types.

</details>

### CLF-4034 · scenario · Elastic Beanstalk and Lambda

A developer wants to deploy a Java web application without designing the infrastructure, but still wants access to the EC2 instances created. Which service fits BEST?

- **A.** AWS Elastic Beanstalk
- **B.** AWS Lambda
- **C.** Amazon WorkMail
- **D.** Amazon S3 static website hosting

<details><summary>Show answer</summary>

**Answer: A**

Beanstalk creates EC2, a load balancer and Auto Scaling for you, and you keep full access to them.

</details>

### CLF-4035 · direct · Elastic Beanstalk and Lambda

In AWS Elastic Beanstalk, which environment tier processes background jobs from an Amazon SQS queue?

- **A.** Database tier
- **B.** Edge tier
- **C.** Web server tier
- **D.** Worker tier

<details><summary>Show answer</summary>

**Answer: D**

Worker environments pull messages from SQS for background processing.

</details>

### CLF-4036 · direct · Elastic Beanstalk and Lambda

How is AWS Lambda priced?

- **A.** By the size of the function's code only
- **B.** By a fixed hourly rate per function
- **C.** By number of requests and the duration of execution (with memory allocated)
- **D.** By the number of servers provisioned

<details><summary>Show answer</summary>

**Answer: C**

Lambda charges per request and per millisecond of duration, which scales with the memory configured.

</details>

### CLF-4037 · direct · Elastic Beanstalk and Lambda

Which of the following are characteristics of serverless computing? (Select TWO.)

- **A.** No servers to provision or manage
- **B.** Customers patch the underlying operating system
- **C.** Fixed capacity that must be pre-purchased
- **D.** Automatic scaling with usage
- **E.** Billing for idle servers

<details><summary>Show answer</summary>

**Answer: A, D**

Serverless removes server management, scales automatically and bills only when code runs.

</details>

## Medium hard

### CLF-4009 · tricky · Compute and launching EC2

An EC2 instance is stopped. Which charges continue to apply?

- **A.** Charges for attached EBS volumes
- **B.** Charges for instance compute hours
- **C.** No charges of any kind
- **D.** Charges for the AMI only

<details><summary>Show answer</summary>

**Answer: A**

A stopped instance isn't billed for compute, but its EBS storage (and any Elastic IP) is still billed.

</details>

### CLF-4010 · tricky · Compute and launching EC2

A company needs to block traffic from one specific malicious IP address. A team member suggests adding a deny rule to the security group. Why won't this work?

- **A.** Security groups do not filter inbound traffic
- **B.** Security groups support only allow rules; use a network ACL deny rule instead
- **C.** Deny rules must be written in user data
- **D.** Security groups can only reference IPv6 addresses

<details><summary>Show answer</summary>

**Answer: B**

Security groups can't deny. Network ACLs (subnet level, stateless) support explicit deny rules.

</details>

### CLF-4011 · scenario · Compute and launching EC2

An instance is rebooted. What happens to its public IPv4 address?

- **A.** It is removed permanently
- **B.** It changes to a new address
- **C.** It becomes an Elastic IP address
- **D.** It stays the same

<details><summary>Show answer</summary>

**Answer: D**

A reboot keeps the instance on the same host with the same IPs. A stop and start can change the public IP.

</details>

### CLF-4012 · direct · Compute and launching EC2

Which AWS compute services run code or containers WITHOUT the customer managing servers? (Select TWO.)

- **A.** AWS Lambda
- **B.** EC2 Dedicated Hosts
- **C.** AWS Fargate
- **D.** Amazon Lightsail
- **E.** Amazon EC2

<details><summary>Show answer</summary>

**Answer: A, C**

Lambda and Fargate are serverless. EC2, Lightsail and Dedicated Hosts all give you servers to manage.

</details>

### CLF-4023 · scenario · Instance families and pricing

A company commits to a consistent amount of compute spend per hour for 1 year, but wants the flexibility to change instance families, Regions, and also cover AWS Lambda and Fargate. Which option fits?

- **A.** Standard Reserved Instances
- **B.** Dedicated Hosts
- **C.** Compute Savings Plans
- **D.** Spot Instances

<details><summary>Show answer</summary>

**Answer: C**

Compute Savings Plans commit to $/hour and apply across EC2 families and Regions, Fargate and Lambda.

</details>

### CLF-4024 · scenario · Instance families and pricing

An in-memory database needs a large amount of RAM relative to CPU. Which instance family is MOST appropriate?

- **A.** Compute optimised (C)
- **B.** Memory optimised (R or X)
- **C.** Burstable general purpose (T)
- **D.** Storage optimised (D)

<details><summary>Show answer</summary>

**Answer: B**

Memory optimised families have a high memory-to-CPU ratio for in-memory workloads.

</details>

### CLF-4025 · tricky · Instance families and pricing

Which statement about T-family (for example t3.micro) instances is TRUE?

- **A.** They always include a GPU
- **B.** They are storage optimised with large local disks
- **C.** They are burstable general purpose instances that can exceed a baseline CPU level using credits
- **D.** They are compute optimised for constant high CPU use

<details><summary>Show answer</summary>

**Answer: C**

T instances are general purpose and burst above a baseline using CPU credits. They suit low average, spiky CPU loads.

</details>

### CLF-4026 · direct · Instance families and pricing

Which of the following are pillars of EC2 cost optimisation? (Select TWO.)

- **A.** Right-size instances to the workload
- **B.** Disable monitoring to save cost
- **C.** Turn off resources when they are not needed (increase elasticity)
- **D.** Always choose the largest instance type
- **E.** Run every workload on Dedicated Hosts

<details><summary>Show answer</summary>

**Answer: A, C**

The four pillars are right-sizing, increasing elasticity, choosing the optimal pricing model and optimising storage.

</details>

### CLF-4038 · scenario · Elastic Beanstalk and Lambda

A company wants a thumbnail generated automatically each time an image is uploaded to an Amazon S3 bucket, with no servers to manage. Which solution is BEST?

- **A.** An EC2 instance that checks the bucket every minute
- **B.** An S3 event notification that triggers an AWS Lambda function
- **C.** An Elastic Beanstalk web server tier
- **D.** A Dedicated Host running a cron job

<details><summary>Show answer</summary>

**Answer: B**

S3 events invoking Lambda is the classic event-driven serverless pattern.

</details>

### CLF-4039 · tricky · Elastic Beanstalk and Lambda

A video processing job takes 2 hours to complete. Why is AWS Lambda NOT a suitable choice for a single run of this job?

- **A.** Lambda requires Dedicated Hosts
- **B.** Lambda only runs in one Region
- **C.** Lambda can't process video
- **D.** A single Lambda invocation can run for at most 15 minutes

<details><summary>Show answer</summary>

**Answer: D**

The 15-minute limit rules out long-running jobs. Use EC2, Fargate or AWS Batch instead.

</details>

### CLF-4040 · direct · Elastic Beanstalk and Lambda

Which components make up an AWS Elastic Beanstalk deployment? (Select TWO.)

- **A.** Hosted zone
- **B.** Environment
- **C.** Backup vault
- **D.** Application
- **E.** Placement group

<details><summary>Show answer</summary>

**Answer: B, D**

An application contains application versions, which are deployed to environments (for example dev and prod).

</details>

### CLF-4041 · scenario · Elastic Beanstalk and Lambda

An Elastic Beanstalk environment must serve a public website through a load balancer and scale across multiple instances. Which environment type should be chosen?

- **A.** Single instance (worker tier)
- **B.** Worker tier with no load balancer
- **C.** Single instance (web server tier)
- **D.** Load balanced (web server tier)

<details><summary>Show answer</summary>

**Answer: D**

A load-balanced web server environment adds an ELB and Auto Scaling across instances.

</details>

## Hard

### CLF-4013 · scenario · Compute and launching EC2

In the Introduction to Amazon EC2 lab, a student tries to change a running instance's type from t3.micro to t3.small, but the option is unavailable. What must the student do first?

- **A.** Detach the security group
- **B.** Reboot the instance
- **C.** Stop the instance
- **D.** Terminate the instance

<details><summary>Show answer</summary>

**Answer: C**

The instance type of an EBS-backed instance can only be changed while it's stopped.

</details>

### CLF-4014 · scenario · Compute and launching EC2

An instance has termination protection enabled. An administrator tries to terminate it from the console. What happens?

- **A.** The instance is stopped instead
- **B.** The instance is terminated immediately
- **C.** AWS Support must approve the termination
- **D.** The termination is refused until termination protection is disabled

<details><summary>Show answer</summary>

**Answer: D**

Termination protection prevents accidental termination through the console, CLI or API until it's turned off.

</details>

### CLF-4015 · tricky · Compute and launching EC2

A user loses the private key file for a key pair used by a running Linux instance. Which statement is correct?

- **A.** The private key can be downloaded again from the EC2 console
- **B.** AWS Support can email the private key
- **C.** AWS doesn't store the private key, so it can't be recovered from AWS; use another access method such as Session Manager or EC2 Instance Connect
- **D.** The instance must be deleted immediately

<details><summary>Show answer</summary>

**Answer: C**

AWS keeps only the public key. The private key is downloaded once, so other access methods are needed.

</details>

### CLF-4027 · calculation · Instance families and pricing

An instance costs $0.10 per hour On-Demand. A Reserved Instance for the same instance gives a 60% discount. If the instance runs 24/7 for a 30-day month (720 hours), how much does the company save that month with the RI?

- **A.** $28.80
- **B.** $60.00
- **C.** $72.00
- **D.** $43.20

<details><summary>Show answer</summary>

**Answer: D**

On-Demand cost = 720 × $0.10 = $72. A 60% saving = $72 × 0.60 = $43.20 (the RI costs $28.80).

</details>

### CLF-4028 · calculation · Instance families and pricing

A Spot price is 80% below the On-Demand price of $0.50 per hour. What does it cost to run 100 hours of this instance on Spot?

- **A.** $50
- **B.** $80
- **C.** $40
- **D.** $10

<details><summary>Show answer</summary>

**Answer: D**

The Spot price is $0.50 × 0.20 = $0.10 per hour. 100 hours × $0.10 = $10.

</details>

### CLF-4029 · tricky · Instance families and pricing

A company needs its instances to run on hardware not shared with other AWS customers, but has no licensing need to see sockets or cores. Which option is the MOST cost-effective fit?

- **A.** Spot Instances
- **B.** Dedicated Instances
- **C.** Capacity Reservations on shared hardware
- **D.** Dedicated Hosts

<details><summary>Show answer</summary>

**Answer: B**

Dedicated Instances isolate hardware per customer without host-level visibility. Dedicated Hosts are for BYOL and cost more. Spot and Capacity Reservations use shared hardware.

</details>

### CLF-4030 · scenario · Instance families and pricing

A data analytics job runs nightly, can be stopped and restarted at any time, and the company wants the lowest possible cost. Which purchasing option should it choose?

- **A.** 3-year Reserved Instances
- **B.** On-Demand Capacity Reservations
- **C.** Dedicated Hosts
- **D.** Spot Instances

<details><summary>Show answer</summary>

**Answer: D**

Interruptible, flexible work at the lowest cost is the Spot use case. Reservations and RIs suit steady, must-run capacity.

</details>

### CLF-4042 · tricky · Elastic Beanstalk and Lambda

A team deploys an application to Elastic Beanstalk and later finds EC2 instances, a load balancer and an Auto Scaling group in their account. Which statement is correct?

- **A.** Beanstalk runs applications without any servers
- **B.** Beanstalk created these resources in the account, and the team can view and manage them
- **C.** These resources belong to AWS and cannot be accessed
- **D.** The resources are free because Beanstalk is free

<details><summary>Show answer</summary>

**Answer: B**

Beanstalk provisions normal AWS resources in your account. You keep control of them and pay for them.

</details>

### CLF-4043 · scenario · Elastic Beanstalk and Lambda

A company runs a small API that receives a few thousand requests per day at random times and is idle most of the time. It wants the LOWEST cost with no server management. Which option is BEST?

- **A.** A 3-year Reserved Instance
- **B.** AWS Lambda behind Amazon API Gateway
- **C.** Two On-Demand EC2 instances running 24/7
- **D.** An Elastic Beanstalk load-balanced environment

<details><summary>Show answer</summary>

**Answer: B**

Lambda bills only per request and duration, so an idle API costs almost nothing. The other options pay for always-on servers.

</details>

### CLF-4044 · direct · Elastic Beanstalk and Lambda

Which TWO statements about AWS Lambda are TRUE? (Select TWO.)

- **A.** Memory can be configured from 128 MB up to 10 GB
- **B.** Customers must patch the Lambda host operating system
- **C.** Lambda requires an Elastic Beanstalk environment
- **D.** Functions run continuously like a web server
- **E.** Functions can be triggered by events from services such as Amazon S3

<details><summary>Show answer</summary>

**Answer: A, E**

Lambda memory ranges from 128 MB to 10,240 MB and functions are event-driven. AWS manages the hosts.

</details>

### CLF-4045 · scenario · Elastic Beanstalk and Lambda

A company wants to compare Elastic Beanstalk and Lambda for a classic, always-on web application that customers use all day. Which statement is MOST accurate?

- **A.** Lambda always fits better, because serverless is cheaper in every case
- **B.** Neither can host web applications
- **C.** Both require the customer to patch operating systems
- **D.** Elastic Beanstalk fits better, because it runs continuously on servers it manages for you

<details><summary>Show answer</summary>

**Answer: D**

For a constant, always-on web app, Beanstalk's continuously running environment is the classic fit. Lambda is ideal for event-driven or spiky workloads.

</details>
