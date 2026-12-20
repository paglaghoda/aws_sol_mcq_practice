# Chapter 4: Compute: EC2 and containers

120 questions. Click **Show answer** to check yourself.

## Easy

### C4-001 · direct · session 8

What does an Amazon Machine Image (AMI) provide?

- **A.** An IAM role for EC2
- **B.** A load balancer configuration
- **C.** The template (OS, software, configuration) used to launch an EC2 instance
- **D.** A virtual network for instances

<details><summary>Show answer</summary>

**Answer: C**

An AMI contains the root volume template, launch permissions and block device mapping.

</details>

### C4-002 · direct · session 8

Where do you place a script that should run automatically when an instance first boots?

- **A.** Instance metadata
- **B.** User data
- **C.** Key pair
- **D.** Security group

<details><summary>Show answer</summary>

**Answer: B**

User data scripts run as root on first boot by default, for example to install Apache.

</details>

### C4-003 · direct · session 8

Which IP address is used to reach the instance metadata service from inside an EC2 instance?

- **A.** 10.0.0.1
- **B.** 127.0.0.1
- **C.** 169.254.169.254
- **D.** 192.168.0.1

<details><summary>Show answer</summary>

**Answer: C**

The link-local address 169.254.169.254 serves instance metadata and user data.

</details>

### C4-004 · direct · session 8

What happens to an instance's auto-assigned public IPv4 address when the instance is stopped and started?

- **A.** It stays the same
- **B.** It's removed permanently and no public IP is assigned
- **C.** It becomes an Elastic IP
- **D.** It changes

<details><summary>Show answer</summary>

**Answer: D**

Auto-assigned public IPs are released on stop and a new one is assigned on start. Use an Elastic IP for a fixed address.

</details>

### C4-005 · direct · session 8

What is an Elastic IP address?

- **A.** A static public IPv4 address you allocate to your account and can remap between instances
- **B.** A private IP inside a VPC
- **C.** A DNS name for a load balancer
- **D.** An IPv6 range

<details><summary>Show answer</summary>

**Answer: A**

Elastic IPs stay with your account until released and can be moved between instances quickly.

</details>

### C4-006 · direct · session 8

Security groups are:

- **A.** Stateful and support allow rules only
- **B.** Stateless and support allow and deny rules
- **C.** Stateful and support deny rules only
- **D.** Applied at the subnet level

<details><summary>Show answer</summary>

**Answer: A**

Return traffic is automatically allowed (stateful), and you can only write allow rules. NACLs are stateless and support deny.

</details>

### C4-007 · direct · session 8

Which part of a key pair does AWS store?

- **A.** The private key
- **B.** Both keys
- **C.** Neither key
- **D.** The public key

<details><summary>Show answer</summary>

**Answer: D**

AWS keeps the public key and places it on the instance. You download the private key once and must keep it safe.

</details>

### C4-008 · direct · session 8

Which EC2 instance state means you are no longer charged for instance usage and the instance can't be restarted?

- **A.** Stopped
- **B.** Terminated
- **C.** Stopping
- **D.** Pending

<details><summary>Show answer</summary>

**Answer: B**

A terminated instance is permanently deleted. A stopped instance can be started again (EBS storage is still charged).

</details>

### C4-009 · direct · session 8

Which feature saves an instance's in-memory (RAM) state to its EBS root volume so it resumes where it left off?

- **A.** Hibernate
- **B.** Reboot
- **C.** Stop
- **D.** Terminate

<details><summary>Show answer</summary>

**Answer: A**

Hibernation writes RAM to the encrypted EBS root volume and restores it on start.

</details>

### C4-010 · direct · session 8

What does a reboot do to an instance's public IPv4 address?

- **A.** Changes it
- **B.** Removes it
- **C.** Keeps it
- **D.** Converts it to an Elastic IP

<details><summary>Show answer</summary>

**Answer: C**

A reboot keeps the instance on the same host with the same IPs. Only stop/start releases the public IP.

</details>

### C4-011 · direct · session 8

AMIs are scoped to:

- **A.** A single AZ
- **B.** A single Region
- **C.** A single VPC
- **D.** All Regions globally

<details><summary>Show answer</summary>

**Answer: B**

AMIs are Regional. Copy an AMI to another Region to launch instances there.

</details>

### C4-012 · direct · session 8

Which TWO are required choices when launching an EC2 instance? (Choose TWO.)

- **A.** A load balancer
- **B.** An Elastic IP
- **C.** A placement group
- **D.** An AMI
- **E.** An instance type

<details><summary>Show answer</summary>

**Answer: D, E**

Every launch needs an AMI and an instance type. Elastic IPs, placement groups and load balancers are optional.

</details>

### C4-013 · direct · session 8

Which feature lets you connect to a Linux instance through the browser using IAM, without managing SSH keys yourself?

- **A.** EC2 Instance Connect
- **B.** User data
- **C.** Elastic IP
- **D.** Placement groups

<details><summary>Show answer</summary>

**Answer: A**

EC2 Instance Connect pushes a short-lived SSH key based on IAM permissions.

</details>

### C4-036 · direct · session 9

Which instance family is optimised for compute-intensive workloads such as batch processing and media transcoding?

- **A.** I (storage optimised)
- **B.** R (memory optimised)
- **C.** T (burstable)
- **D.** C (compute optimised)

<details><summary>Show answer</summary>

**Answer: D**

C instances have a high ratio of vCPU to memory.

</details>

### C4-037 · direct · session 9

Which instance family is BEST for in-memory databases and large in-memory caches?

- **A.** T (burstable)
- **B.** R / X (memory optimised)
- **C.** C (compute optimised)
- **D.** D (dense storage)

<details><summary>Show answer</summary>

**Answer: B**

Memory optimised families have a high memory-to-vCPU ratio.

</details>

### C4-038 · direct · session 9

T-family instances such as t3.micro are designed for:

- **A.** GPU training
- **B.** High sequential disk throughput
- **C.** Workloads with low baseline CPU that occasionally burst
- **D.** Constant 100% CPU workloads

<details><summary>Show answer</summary>

**Answer: C**

Burstable instances earn CPU credits while idle and spend them during bursts.

</details>

### C4-039 · direct · session 9

Which pricing option offers the LARGEST discount but can be interrupted with a two-minute warning?

- **A.** On-Demand Instances
- **B.** Savings Plans
- **C.** Reserved Instances
- **D.** Spot Instances

<details><summary>Show answer</summary>

**Answer: D**

Spot uses spare capacity at up to 90% off, but AWS can reclaim it with a 2-minute notice.

</details>

### C4-040 · direct · session 9

Which pricing option requires no commitment and is billed per second (Linux) for the time instances run?

- **A.** On-Demand
- **B.** Savings Plans
- **C.** Dedicated Hosts with a 3-year term
- **D.** Reserved Instances

<details><summary>Show answer</summary>

**Answer: A**

On-Demand is pay-as-you-go with no commitment.

</details>

### C4-041 · direct · session 9

Which option lets you use existing per-socket or per-core software licences on dedicated physical servers?

- **A.** Dedicated Hosts
- **B.** Spot Instances
- **C.** On-Demand shared tenancy
- **D.** Savings Plans

<details><summary>Show answer</summary>

**Answer: A**

Dedicated Hosts give visibility of sockets and cores for bring-your-own-licence (BYOL).

</details>

### C4-042 · direct · session 9

Which placement group packs instances close together in one AZ for the lowest network latency?

- **A.** Spread
- **B.** Cluster
- **C.** Regional
- **D.** Partition

<details><summary>Show answer</summary>

**Answer: B**

Cluster placement groups suit HPC and tightly coupled workloads.

</details>

### C4-043 · direct · session 9

What is the maximum number of running instances per AZ in a spread placement group?

- **A.** Unlimited
- **B.** 7
- **C.** 3
- **D.** 10

<details><summary>Show answer</summary>

**Answer: B**

Spread groups place each instance on distinct hardware, with a limit of 7 per AZ per group.

</details>

### C4-044 · direct · session 9

What does the 'g' in an instance type such as m7g.large indicate?

- **A.** Gen 2 networking
- **B.** General purpose only
- **C.** AWS Graviton (Arm-based) processor
- **D.** GPU accelerated

<details><summary>Show answer</summary>

**Answer: C**

'g' means Graviton, which gives better price-performance for many workloads.

</details>

### C4-045 · direct · session 9

Which Savings Plan applies to EC2, AWS Fargate and AWS Lambda usage?

- **A.** Standard Reserved Instances
- **B.** Convertible Reserved Instances
- **C.** EC2 Instance Savings Plans
- **D.** Compute Savings Plans

<details><summary>Show answer</summary>

**Answer: D**

Compute Savings Plans are the most flexible: any family, size, Region, OS, plus Fargate and Lambda.

</details>

### C4-046 · direct · session 9

Which TWO are valid Reserved Instance term lengths? (Choose TWO.)

- **A.** 1 year
- **B.** 3 years
- **C.** 6 months
- **D.** 5 years
- **E.** 1 month

<details><summary>Show answer</summary>

**Answer: A, B**

Standard and Convertible RIs come in 1-year or 3-year terms.

</details>

### C4-047 · direct · session 9

Which tool recommends right-sized EC2 instance types based on utilisation metrics?

- **A.** IAM Access Analyzer
- **B.** Amazon Macie
- **C.** AWS Compute Optimizer
- **D.** AWS Artifact

<details><summary>Show answer</summary>

**Answer: C**

Compute Optimizer analyses CloudWatch metrics to recommend better-fitting instance types.

</details>

### C4-048 · direct · session 9

In the instance type c5ad.8xlarge, what does the 'd' indicate?

- **A.** Double memory
- **B.** Deep learning accelerator
- **C.** Dedicated tenancy
- **D.** Local NVMe instance store disks

<details><summary>Show answer</summary>

**Answer: D**

Here 'a' = AMD processor and 'd' = local NVMe instance storage.

</details>

### C4-072 · direct · session 10

Which AWS service is a managed registry for storing container images?

- **A.** Amazon EKS
- **B.** Amazon ECS
- **C.** AWS Fargate
- **D.** Amazon ECR

<details><summary>Show answer</summary>

**Answer: D**

Elastic Container Registry stores, scans and serves Docker/OCI images.

</details>

### C4-073 · direct · session 10

Which AWS service runs managed Kubernetes clusters?

- **A.** Amazon EKS
- **B.** Amazon ECS
- **C.** AWS Elastic Beanstalk
- **D.** Amazon ECR

<details><summary>Show answer</summary>

**Answer: A**

Elastic Kubernetes Service runs the Kubernetes control plane for you.

</details>

### C4-074 · direct · session 10

Which service runs containers without you managing servers or clusters of EC2 instances?

- **A.** Amazon EBS
- **B.** AWS Fargate
- **C.** AWS Outposts
- **D.** Amazon EC2

<details><summary>Show answer</summary>

**Answer: B**

Fargate is serverless compute for ECS and EKS.

</details>

### C4-075 · direct · session 10

In Amazon ECS, which object describes the container image, CPU, memory and ports for a task?

- **A.** Service
- **B.** Capacity provider
- **C.** Cluster
- **D.** Task definition

<details><summary>Show answer</summary>

**Answer: D**

A task definition is the JSON blueprint for running one or more containers.

</details>

### C4-076 · direct · session 10

In Amazon ECS, which object keeps a desired number of tasks running and can register them with a load balancer?

- **A.** Container instance
- **B.** Service
- **C.** Repository
- **D.** Task definition

<details><summary>Show answer</summary>

**Answer: B**

An ECS service maintains the desired count and replaces failed tasks.

</details>

### C4-077 · direct · session 10

Who manages the Kubernetes control plane in Amazon EKS?

- **A.** Nobody; EKS has no control plane
- **B.** AWS Support on request
- **C.** The customer, on EC2
- **D.** AWS, running it across multiple AZs

<details><summary>Show answer</summary>

**Answer: D**

EKS runs a highly available control plane across three AZs.

</details>

### C4-078 · direct · session 10

Which service lets you upload application code and automatically handles provisioning, load balancing and scaling?

- **A.** Amazon EKS
- **B.** AWS Elastic Beanstalk
- **C.** Amazon ECR
- **D.** AWS Outposts

<details><summary>Show answer</summary>

**Answer: B**

Elastic Beanstalk is a PaaS that creates the environment for you.

</details>

### C4-079 · direct · session 10

Compared with virtual machines, containers:

- **A.** Share the host OS kernel and start in seconds
- **B.** Can't run on AWS
- **C.** Require Dedicated Hosts
- **D.** Each include a full guest OS

<details><summary>Show answer</summary>

**Answer: A**

Containers package an app and its dependencies but share the host kernel, so they're lightweight.

</details>

### C4-080 · direct · session 10

Which TWO launch types / compute options can run Amazon ECS tasks? (Choose TWO.)

- **A.** Amazon RDS
- **B.** AWS Fargate
- **C.** AWS Glue
- **D.** Amazon S3
- **E.** EC2 instances

<details><summary>Show answer</summary>

**Answer: B, E**

ECS tasks run on EC2 container instances or on Fargate.

</details>

### C4-081 · direct · session 10

In Elastic Beanstalk, which environment tier is meant for background jobs that pull work from an Amazon SQS queue?

- **A.** Batch tier
- **B.** Web server environment
- **C.** Worker environment
- **D.** Container environment

<details><summary>Show answer</summary>

**Answer: C**

Worker environments process messages from an SQS queue. Web server environments serve HTTP requests.

</details>

### C4-082 · direct · session 10

Which ECS role is used by the ECS agent to pull images from ECR and send logs to CloudWatch?

- **A.** Task execution role
- **B.** Service-linked role for EKS
- **C.** Task role
- **D.** Instance profile of the load balancer

<details><summary>Show answer</summary>

**Answer: A**

The task execution role gives the platform permissions to start the task.

</details>

### C4-083 · direct · session 10

Which ECS role is used by the application code inside the container to call AWS services such as S3?

- **A.** Task execution role
- **B.** EC2 key pair
- **C.** Elastic Beanstalk instance profile
- **D.** Task role

<details><summary>Show answer</summary>

**Answer: D**

The task role gives the app its own permissions, separate from the execution role.

</details>

### C4-084 · direct · session 10

Which feature of Amazon ECR helps find known software vulnerabilities in images?

- **A.** Placement groups
- **B.** Hibernation
- **C.** Lifecycle hooks
- **D.** Image scanning

<details><summary>Show answer</summary>

**Answer: D**

ECR supports basic and enhanced (Inspector-based) image scanning.

</details>

### C4-108 · direct · session 8

Which EC2 feature lets you add tags such as Name=web-01 to an instance at launch?

- **A.** User data
- **B.** Name and tags in the launch wizard
- **C.** Placement groups
- **D.** Key pairs

<details><summary>Show answer</summary>

**Answer: B**

Tags are key-value labels used for organisation, cost allocation and automation.

</details>

## Medium

### C4-014 · scenario · session 8

A web server's public IP keeps changing after maintenance stop/starts, which breaks a partner's firewall allow-list. What is the simplest fix?

- **A.** Use the private IP in the firewall
- **B.** Reboot instead of stopping, forever
- **C.** Allocate an Elastic IP and associate it with the instance
- **D.** Enable hibernation

<details><summary>Show answer</summary>

**Answer: C**

An Elastic IP stays the same across stop/start.

</details>

### C4-015 · scenario · session 8

A database tier must accept MySQL traffic only from the web servers, which scale in and out and change IPs. What is the BEST security group rule on the database?

- **A.** Allow TCP 3306 from each web server's current IP
- **B.** Allow all traffic from the VPC CIDR
- **C.** Allow TCP 3306 from 0.0.0.0/0
- **D.** Allow TCP 3306 with the source set to the web tier's security group

<details><summary>Show answer</summary>

**Answer: D**

Referencing the web tier's security group automatically covers any instance in that group, whatever its IP.

</details>

### C4-016 · scenario · session 8

An application on EC2 must stop SSRF attacks from stealing role credentials through the metadata service. What should be configured?

- **A.** Disable the instance profile
- **B.** Use a larger instance type
- **C.** Assign an Elastic IP
- **D.** Require IMDSv2 (session tokens) on the instance

<details><summary>Show answer</summary>

**Answer: D**

IMDSv2 needs a session token obtained with a PUT request, which blocks most SSRF-based credential theft.

</details>

### C4-017 · scenario · session 8

A company needs to launch identical, preconfigured web servers in seconds during scale-out events. Installing software through user data takes 10 minutes. What is the BEST approach?

- **A.** Use instance store volumes
- **B.** Run user data twice
- **C.** Create a golden AMI with the software pre-installed and launch from it
- **D.** Use a larger instance type

<details><summary>Show answer</summary>

**Answer: C**

Baking software into an AMI removes long boot-time installs.

</details>

### C4-018 · scenario · session 8

A team needs to run the same configured server in another Region for disaster recovery. What must they do with their custom AMI?

- **A.** Nothing; AMIs are global
- **B.** Copy the AMI to the target Region
- **C.** Share the AMI with another account
- **D.** Convert the AMI to a snapshot

<details><summary>Show answer</summary>

**Answer: B**

AMIs are Regional, so copy the AMI to launch it elsewhere.

</details>

### C4-019 · tricky · session 8

An exam option suggests 'add a deny rule to the security group to block a malicious IP'. Why is this wrong?

- **A.** Deny rules must be in user data
- **B.** Security groups only support allow rules; use a network ACL deny rule
- **C.** Security groups can't reference IPs
- **D.** Security groups only work on IPv6

<details><summary>Show answer</summary>

**Answer: B**

To explicitly block an IP, use a NACL (stateless, supports deny) or AWS WAF.

</details>

### C4-020 · scenario · session 8

A developer lost the private key file for a Linux EC2 instance. The instance has the SSM agent and an instance profile with Session Manager permissions. What is the FASTEST way to regain shell access?

- **A.** Ask AWS Support for the private key
- **B.** Terminate the instance
- **C.** Create a new key pair and attach it to the running instance from the console
- **D.** Connect with AWS Systems Manager Session Manager

<details><summary>Show answer</summary>

**Answer: D**

Session Manager gives shell access through IAM without SSH keys or an open port 22. AWS never has your private key.

</details>

### C4-021 · direct · session 8

Which TWO statements about Elastic IP addresses are TRUE? (Choose TWO.)

- **A.** You're charged for an Elastic IP whether or not it's attached to a running instance
- **B.** By default each account can have 5 Elastic IPs per Region
- **C.** Elastic IPs change when the instance stops
- **D.** Elastic IPs are free when attached
- **E.** Elastic IPs are global across Regions

<details><summary>Show answer</summary>

**Answer: A, B**

Since February 2024 all public IPv4 addresses cost money, attached or not. The default quota is 5 per Region, and EIPs are Regional.

</details>

### C4-022 · scenario · session 8

In the café lab, the Apache test page doesn't load in the browser from the instance's public IP, although Apache is running. What is the MOST likely cause?

- **A.** IMDSv2 is enabled
- **B.** The security group doesn't allow inbound TCP 80
- **C.** The instance needs an Elastic IP
- **D.** The AMI doesn't support HTTP

<details><summary>Show answer</summary>

**Answer: B**

Inbound HTTP must be allowed in the security group. A timeout usually means a missing rule.

</details>

### C4-023 · calculation · session 8

An Elastic IP costs $0.005 per hour. A company keeps 4 Elastic IPs allocated all month (720 hours), whether in use or not. What is the monthly cost?

- **A.** $3.60
- **B.** $28.80
- **C.** $14.40
- **D.** $0

<details><summary>Show answer</summary>

**Answer: C**

4 × $0.005 × 720 = $14.40.

</details>

### C4-035 · direct · session 8

Which TWO statements about EC2 key pairs are TRUE? (Choose TWO.)

- **A.** The private key is stored in the AMI
- **B.** If you lose the private key, AWS can't recover it
- **C.** Key pairs are Regional
- **D.** Key pairs are required for Session Manager
- **E.** AWS emails the private key on request

<details><summary>Show answer</summary>

**Answer: B, C**

Key pairs are per Region, and AWS keeps only the public key.

</details>

### C4-049 · scenario · session 9

A company runs a steady production web tier 24/7 and expects to keep it for 3 years, but may switch instance families as new generations launch. Which pricing option gives a large discount with family flexibility?

- **A.** Convertible Reserved Instances or a Compute Savings Plan
- **B.** Spot Instances
- **C.** On-Demand Instances
- **D.** Standard Reserved Instances for one family

<details><summary>Show answer</summary>

**Answer: A**

Convertible RIs and Compute Savings Plans allow family changes while keeping a commitment discount.

</details>

### C4-050 · scenario · session 9

A genomics pipeline runs thousands of independent jobs that checkpoint progress. Jobs can restart if interrupted. Cost is the main concern. Which option is BEST?

- **A.** Spot Instances
- **B.** Standard Reserved Instances
- **C.** On-Demand only
- **D.** Dedicated Hosts

<details><summary>Show answer</summary>

**Answer: A**

Fault-tolerant, interruptible, flexible work is the classic Spot case.

</details>

### C4-051 · scenario · session 9

A Cassandra cluster must be rack-aware so that a rack failure affects only one group of nodes. Which placement group fits?

- **A.** Spread
- **B.** Cluster
- **C.** Partition
- **D.** None

<details><summary>Show answer</summary>

**Answer: C**

Partition placement groups spread groups of instances across separate racks and expose partition numbers to the application.

</details>

### C4-052 · scenario · session 9

A company runs 3 critical domain controllers that must never share underlying hardware. Which placement strategy is BEST?

- **A.** Dedicated Hosts on one host
- **B.** Partition placement group with 1 partition
- **C.** Spread placement group
- **D.** Cluster placement group

<details><summary>Show answer</summary>

**Answer: C**

Spread groups put each instance on distinct hardware, which suits a small number of critical instances.

</details>

### C4-053 · tricky · session 9

A team puts its web tier in a cluster placement group 'for high availability'. What is the problem?

- **A.** Cluster groups cost extra per hour
- **B.** Cluster groups can't run web servers
- **C.** Cluster groups are in a single AZ and close together, which increases the impact of a failure
- **D.** Cluster groups are limited to 2 instances

<details><summary>Show answer</summary>

**Answer: C**

Cluster placement is for low-latency performance, not HA. A single AZ or rack issue can affect them all.

</details>

### C4-054 · direct · session 9

Which TWO workloads are poor fits for Spot Instances? (Choose TWO.)

- **A.** Stateless batch image rendering
- **B.** Big data analytics with checkpointing
- **C.** A payment transaction processor that must complete without interruption
- **D.** CI/CD build agents that can retry
- **E.** A primary production database

<details><summary>Show answer</summary>

**Answer: C, E**

Spot can be interrupted, so it doesn't suit stateful or must-complete work.

</details>

### C4-055 · scenario · session 9

A company must make sure capacity for 20 m5.xlarge instances is always available in one AZ for disaster recovery, without a long-term commitment. Which option fits?

- **A.** On-Demand Capacity Reservations
- **B.** Compute Savings Plans
- **C.** Spot Fleet
- **D.** Spot Instances

<details><summary>Show answer</summary>

**Answer: A**

Capacity Reservations guarantee capacity in a specific AZ and can be cancelled at any time. Savings Plans give discounts but don't reserve capacity.

</details>

### C4-056 · calculation · session 9

An instance costs $0.20/hour On-Demand. A 3-year Standard RI gives 60% off. What is the effective hourly price with the RI?

- **A.** $0.12
- **B.** $0.06
- **C.** $0.08
- **D.** $0.14

<details><summary>Show answer</summary>

**Answer: C**

$0.20 × (1 − 0.60) = $0.08 per hour.

</details>

### C4-057 · calculation · session 9

A Spot price is 70% below the On-Demand price of $0.50/hour. How much does 1,000 instance-hours cost on Spot?

- **A.** $500
- **B.** $70
- **C.** $350
- **D.** $150

<details><summary>Show answer</summary>

**Answer: D**

Spot = $0.50 × 0.30 = $0.15/hour; × 1,000 = $150.

</details>

### C4-058 · tricky · session 9

A company wants Dedicated Instances so its instances don't share hardware with other AWS customers, but has no licensing need to see sockets or cores. Which option is the closest fit?

- **A.** Dedicated Instances
- **B.** Capacity Reservations
- **C.** Dedicated Hosts
- **D.** Spot Instances

<details><summary>Show answer</summary>

**Answer: A**

Dedicated Instances give hardware isolation without host-level visibility or control. Dedicated Hosts add BYOL visibility, usually at higher cost.

</details>

### C4-059 · scenario · session 9

A web app's load is steady at 10 instances all day, with peaks to 30 for a few hours. Which purchasing mix is MOST cost-effective while staying reliable?

- **A.** Commit (RI/Savings Plan) for the 10 baseline instances and use On-Demand or Spot for the peaks with Auto Scaling
- **B.** Use only On-Demand
- **C.** Buy RIs for 30 instances
- **D.** Use only Spot for all 30

<details><summary>Show answer</summary>

**Answer: A**

Cover the steady baseline with commitments and the variable peaks with flexible capacity.

</details>

### C4-085 · scenario · session 10

A team already runs Kubernetes on premises with Helm charts and kubectl scripts. They want to move to AWS with minimal changes. Which service is BEST?

- **A.** AWS Elastic Beanstalk
- **B.** Amazon EKS
- **C.** AWS Lambda
- **D.** Amazon ECS

<details><summary>Show answer</summary>

**Answer: B**

EKS is upstream-compatible Kubernetes, so existing manifests and tooling keep working.

</details>

### C4-086 · scenario · session 10

A small team is building a new containerised microservice and has no one to patch or scale servers. Which option requires the LEAST operational overhead?

- **A.** Amazon EKS with self-managed nodes
- **B.** Amazon ECS on AWS Fargate
- **C.** Amazon ECS on EC2
- **D.** Self-managed Docker on EC2

<details><summary>Show answer</summary>

**Answer: B**

Fargate removes server management. ECS is simpler to operate than Kubernetes for a new service.

</details>

### C4-087 · scenario · session 10

Containers need a custom kernel module and GPU drivers installed on the host. Which option is required?

- **A.** Elastic Beanstalk single-container on Fargate
- **B.** AWS Lambda
- **C.** AWS Fargate
- **D.** Amazon ECS (or EKS) on EC2 instances

<details><summary>Show answer</summary>

**Answer: D**

Fargate doesn't allow host-level customisation, so use EC2-backed capacity.

</details>

### C4-088 · tricky · session 10

A container in ECS can pull its image but the application gets AccessDenied when reading from DynamoDB. Which role is MOST likely missing permissions?

- **A.** The task execution role
- **B.** The ALB security group
- **C.** The ECR repository policy
- **D.** The task role

<details><summary>Show answer</summary>

**Answer: D**

Pulling images uses the execution role, which works. App calls use the task role, which lacks DynamoDB access.

</details>

### C4-089 · scenario · session 10

A developer wants to deploy a PHP web app quickly, with AWS handling the load balancer and Auto Scaling, but still wants access to the EC2 instances. Which service fits BEST?

- **A.** AWS Fargate
- **B.** AWS Elastic Beanstalk
- **C.** Amazon S3 static website hosting
- **D.** Amazon EKS

<details><summary>Show answer</summary>

**Answer: B**

Beanstalk provisions EC2, ELB and Auto Scaling, and you keep full access to the resources.

</details>

### C4-090 · direct · session 10

Which TWO are characteristics of AWS Fargate? (Choose TWO.)

- **A.** There are no EC2 instances for you to patch
- **B.** You pay for vCPU and memory used by tasks or pods
- **C.** You can SSH into the underlying host
- **D.** It only works with Amazon ECR images
- **E.** It requires Reserved Instances

<details><summary>Show answer</summary>

**Answer: A, B**

Fargate is serverless and billed per vCPU and GB used. You can't reach or manage the hosts.

</details>

### C4-091 · scenario · session 10

An ECS service must run 4 tasks behind an Application Load Balancer and replace unhealthy tasks automatically. What should be configured?

- **A.** An ECS service with desired count 4 and an ALB target group
- **B.** An ECR lifecycle policy
- **C.** 4 standalone RunTask calls
- **D.** A task definition with 4 containers

<details><summary>Show answer</summary>

**Answer: A**

Services keep the desired count, integrate with load balancers and replace failed tasks.

</details>

### C4-092 · calculation · session 10

A Fargate task uses 1 vCPU and 2 GB memory. Assume $0.04 per vCPU-hour and $0.0045 per GB-hour. What does it cost to run 10 such tasks for 100 hours?

- **A.** $4.90
- **B.** $40
- **C.** $49
- **D.** $9

<details><summary>Show answer</summary>

**Answer: C**

Per task-hour: 1 × 0.04 + 2 × 0.0045 = $0.049. 10 tasks × 100 h × 0.049 = $49.

</details>

### C4-093 · scenario · session 10

A company wants old, untagged images in ECR deleted automatically to control storage cost. What should they configure?

- **A.** An S3 lifecycle rule
- **B.** An ECS task definition revision
- **C.** An IAM password policy
- **D.** An ECR lifecycle policy

<details><summary>Show answer</summary>

**Answer: D**

ECR lifecycle policies expire images based on age, count or tag status.

</details>

### C4-094 · tricky · session 10

An answer option says 'Use Amazon ECR to run the containers.' Why is this wrong?

- **A.** ECR can't store Docker images
- **B.** ECR only works with Lambda
- **C.** ECR only stores images; ECS, EKS or Fargate run them
- **D.** ECR requires Kubernetes

<details><summary>Show answer</summary>

**Answer: C**

Registry ≠ orchestrator. ECR is the warehouse; ECS/EKS schedule and run containers.

</details>

### C4-107 · tricky · session 10

A question asks for 'containers with the LEAST operational overhead and no Kubernetes requirement'. Which option should be eliminated FIRST?

- **A.** Amazon EKS with self-managed EC2 nodes
- **B.** Amazon ECS on Fargate
- **C.** AWS App Runner
- **D.** Elastic Beanstalk Docker platform

<details><summary>Show answer</summary>

**Answer: A**

Self-managed Kubernetes nodes have the most overhead and Kubernetes isn't needed.

</details>

### C4-109 · scenario · session 8

A company wants every new instance to start Apache automatically after launch, without building a custom AMI. What is the simplest way?

- **A.** Use a spread placement group
- **B.** Attach an Elastic IP
- **C.** Use instance metadata
- **D.** Add an install-and-start script to user data

<details><summary>Show answer</summary>

**Answer: D**

User data runs on first boot, which is ideal for small bootstrap tasks.

</details>

### C4-110 · tricky · session 8

An instance's application reads http://169.254.169.254/latest/meta-data/iam/security-credentials/ and gets a 401 error. What is the MOST likely reason?

- **A.** The security group blocks port 80
- **B.** IMDSv2 is required and the app didn't send a session token
- **C.** The instance has no public IP
- **D.** Metadata only works on Windows

<details><summary>Show answer</summary>

**Answer: B**

With IMDSv2 required, requests need a token from a PUT to /latest/api/token. Without it they get 401.

</details>

### C4-112 · scenario · session 9

A dev/test environment is used only 9 a.m. to 6 p.m. on weekdays. What is the simplest way to cut its EC2 costs?

- **A.** Use a cluster placement group
- **B.** Stop the instances outside working hours on a schedule
- **C.** Use Dedicated Hosts
- **D.** Buy 3-year RIs

<details><summary>Show answer</summary>

**Answer: B**

Running 45 of 168 weekly hours cuts compute cost by about 73%. Commitments would waste money on idle hours.

</details>

### C4-113 · calculation · session 9

A dev server costs $0.20/hour and runs 24/7. If it runs only 10 hours per day on 22 working days per month instead of 720 hours, what is the new monthly cost?

- **A.** $144
- **B.** $44
- **C.** $100
- **D.** $22

<details><summary>Show answer</summary>

**Answer: B**

10 × 22 = 220 hours × $0.20 = $44, versus $144 for 720 hours.

</details>

### C4-114 · direct · session 9

Which TWO instance families are optimised for storage-intensive workloads with high local disk I/O? (Choose TWO.)

- **A.** C (for example c7g)
- **B.** P (for example p5)
- **C.** I (for example i4i)
- **D.** T (for example t3)
- **E.** D (for example d3)

<details><summary>Show answer</summary>

**Answer: C, E**

I and D (and H) families are storage optimised. T is burstable, C is compute and P is GPU.

</details>

### C4-116 · scenario · session 10

A team runs ECS on EC2 and wants the cluster to add EC2 instances automatically when tasks can't be placed due to lack of capacity. What should they use?

- **A.** An ECR lifecycle policy
- **B.** A larger task definition
- **C.** Elastic IPs
- **D.** ECS capacity providers with managed scaling (Auto Scaling group)

<details><summary>Show answer</summary>

**Answer: D**

Capacity providers link ECS to an Auto Scaling group and scale it based on task demand.

</details>

### C4-117 · direct · session 10

Which TWO statements about ECS clusters are TRUE? (Choose TWO.)

- **A.** A cluster must run in a single AZ
- **B.** A cluster can only run one task
- **C.** A cluster is a logical grouping of tasks or services and their capacity
- **D.** A cluster stores container images
- **E.** A cluster can use both Fargate and EC2 capacity providers

<details><summary>Show answer</summary>

**Answer: C, E**

Clusters group workloads and capacity. Images live in ECR, and clusters span AZs.

</details>

## Hard

### C4-024 · scenario · session 8

A web application needs a highly available, fixed entry point. A junior engineer proposes moving an Elastic IP to a standby instance with a script when the primary fails. Which design is BETTER?

- **A.** Run instances across multiple AZs behind an Application Load Balancer, using DNS (Route 53 alias) for the entry point
- **B.** Use two Elastic IPs on one instance
- **C.** Use a larger instance with an Elastic IP
- **D.** Use a placement group with an Elastic IP

<details><summary>Show answer</summary>

**Answer: A**

Load balancers across AZs give built-in health checks and automatic failover. Remapping Elastic IPs with scripts is fragile and slow.

</details>

### C4-025 · tricky · session 8

An EC2 instance in a public subnet has a security group allowing inbound TCP 443 from 0.0.0.0/0, and no outbound rules except the default. A client connects on 443. Is the response traffic allowed out?

- **A.** No, an outbound rule for the client's port is required
- **B.** Only if the NACL is stateful
- **C.** Only if the instance has an Elastic IP
- **D.** Yes, security groups are stateful, so return traffic is allowed automatically

<details><summary>Show answer</summary>

**Answer: D**

Security groups track connections, so responses to allowed inbound traffic are permitted. (NACLs are stateless and need explicit rules both ways.)

</details>

### C4-026 · scenario · session 8

A company must encrypt the root volume of instances launched from an unencrypted AMI it owns. Which approach works?

- **A.** Enable encryption on the running instance's volume in place
- **B.** Assign a KMS key to the security group
- **C.** Add an encrypted user data script
- **D.** Copy the AMI with encryption enabled (or turn on EBS encryption by default) and launch from the encrypted copy

<details><summary>Show answer</summary>

**Answer: D**

Copying an AMI with encryption creates encrypted snapshots. EBS encryption by default also encrypts new volumes. Existing volumes can't be encrypted in place.

</details>

### C4-027 · direct · session 8

Which TWO statements about user data are TRUE? (Choose TWO.)

- **A.** User data can be at most 1 MB
- **B.** User data is encrypted and safe for passwords
- **C.** User data runs on every reboot by default
- **D.** User data runs with root privileges
- **E.** By default, user data scripts run only on the first boot

<details><summary>Show answer</summary>

**Answer: D, E**

User data runs once as root by default and is limited to 16 KB. It can be read from metadata, so never put secrets in it.

</details>

### C4-028 · scenario · session 8

An app on EC2 gets temporary credentials via instance metadata. A security review shows that IMDSv1 is still enabled. The team wants to enforce IMDSv2 on all NEW instances across the account with the least effort. What should they do?

- **A.** Modify each AMI
- **B.** Remove the 169.254.169.254 route
- **C.** Disable instance profiles
- **D.** Set the account-level default for instance metadata to require IMDSv2 (or use an SCP/IAM condition on ec2:MetadataHttpTokens)

<details><summary>Show answer</summary>

**Answer: D**

Account defaults plus a condition requiring ec2:MetadataHttpTokens = required enforce IMDSv2 at launch.

</details>

### C4-029 · tricky · session 8

A company stops an EBS-backed instance overnight to save money. Which charges continue while it's stopped?

- **A.** No charges at all
- **B.** Instance hourly compute charges
- **C.** EBS volume storage and any Elastic IPs or public IPv4 addresses allocated
- **D.** Only data transfer charges

<details><summary>Show answer</summary>

**Answer: C**

Stopped instances don't incur compute charges, but attached EBS volumes and allocated public IPv4 / Elastic IPs are still billed.

</details>

### C4-030 · scenario · session 8

An application needs one static public IPv4 per instance for licensing. Instances are in an Auto Scaling group. Which approach BEST maintains the static IPs when instances are replaced?

- **A.** Allocate a pool of Elastic IPs and use a lifecycle hook or launch script to associate a free EIP on launch
- **B.** Put the instances in a cluster placement group
- **C.** Use the instance's private IP
- **D.** Use auto-assigned public IPs

<details><summary>Show answer</summary>

**Answer: A**

Elastic IPs can be reassociated automatically to replacement instances. Auto-assigned IPs change.

</details>

### C4-031 · scenario · session 8

An engineer needs to give another AWS account permission to launch instances from a private AMI encrypted with a customer managed KMS key. Which TWO steps are required? (Choose TWO.)

- **A.** Grant the other account permission to use the KMS key
- **B.** Copy the AMI to every Region
- **C.** Share the root user credentials
- **D.** Share the AMI (modify launch permissions) with the other account
- **E.** Make the AMI public

<details><summary>Show answer</summary>

**Answer: A, D**

Sharing an encrypted AMI needs both the launch permission and access to the KMS key used to encrypt its snapshots.

</details>

### C4-032 · calculation · session 8

Auto-assigned public IPv4 addresses cost $0.005 per hour. A company runs 30 instances with public IPs 24/7. By moving 25 of them behind a load balancer in private subnets (no public IPs), how much do they save per month on IPv4 charges (720 hours)?

- **A.** $90
- **B.** $18
- **C.** $108
- **D.** $0

<details><summary>Show answer</summary>

**Answer: A**

25 × $0.005 × 720 = $90 saved. The other 5 still cost $18.

</details>

### C4-033 · tricky · session 8

A question asks for the MOST secure way to give administrators shell access to private-subnet instances that have no public IPs and no inbound rules. Which is BEST?

- **A.** AWS Systems Manager Session Manager
- **B.** A bastion host with port 22 open to 0.0.0.0/0
- **C.** Elastic IPs on every instance
- **D.** Storing private keys in S3

<details><summary>Show answer</summary>

**Answer: A**

Session Manager needs no open inbound ports, bastion or keys, and access is logged and controlled by IAM.

</details>

### C4-034 · scenario · session 8

After stop/start, an instance's application fails because it read its public IP once from metadata at install time and saved it in a config file. What is the BEST long-term fix?

- **A.** Increase the instance size
- **B.** Use hibernation
- **C.** Never stop the instance
- **D.** Read the current IP from instance metadata at runtime (or use a stable DNS name / Elastic IP)

<details><summary>Show answer</summary>

**Answer: D**

Applications should look up dynamic values from metadata at runtime or use stable endpoints.

</details>

### C4-060 · calculation · session 9

A company runs 10 instances 24/7 at $0.10/hour On-Demand. A 1-year Savings Plan gives 40% off committed usage. What is the yearly saving? (Use 8,760 hours/year.)

- **A.** $350.40
- **B.** $3,504
- **C.** $8,760
- **D.** $5,256

<details><summary>Show answer</summary>

**Answer: B**

On-Demand yearly = 10 × 0.10 × 8,760 = $8,760. Saving = 40% × $8,760 = $3,504.

</details>

### C4-061 · calculation · session 9

A workload needs 1,000 vCPU-hours per day. Option A: c-type instances with 16 vCPUs at $0.68/hour. Option B: m-type instances with 16 vCPUs at $0.77/hour. The workload is CPU-bound and memory needs are low. What is the daily cost difference?

- **A.** Option A saves about $5.63 per day
- **B.** Option B saves about $5.63 per day
- **C.** Option A saves about $0.09 per day
- **D.** They cost the same

<details><summary>Show answer</summary>

**Answer: A**

1,000 ÷ 16 = 62.5 instance-hours. A = 62.5 × 0.68 = $42.50; B = 62.5 × 0.77 = $48.13. A saves about $5.63 per day.

</details>

### C4-062 · calculation · session 9

A spread placement group is used across 3 AZs. What is the maximum number of running instances the group can hold?

- **A.** 3
- **B.** Unlimited
- **C.** 7
- **D.** 21

<details><summary>Show answer</summary>

**Answer: D**

Spread groups allow 7 instances per AZ: 3 × 7 = 21.

</details>

### C4-063 · scenario · session 9

An HPC application needs the lowest latency between 50 instances AND must keep running if one AZ fails. Which design BEST balances both?

- **A.** Two cluster placement groups in two AZs, with the application able to fail over between them
- **B.** One cluster placement group spanning three AZs
- **C.** A spread placement group of 50 instances in one AZ
- **D.** A partition group with 1 partition

<details><summary>Show answer</summary>

**Answer: A**

A cluster group can't span AZs. For both low latency and AZ resilience, use a cluster in each AZ with failover. A spread group allows only 7 per AZ.

</details>

### C4-064 · tricky · session 9

A company bought Standard RIs for m5.large in us-east-1 but now wants to move to m7g instances. What is TRUE?

- **A.** Standard RIs can't change instance family; they can be sold on the RI Marketplace, whereas Convertible RIs could be exchanged
- **B.** RIs can be cancelled for a full refund
- **C.** Standard RIs automatically convert to the new family
- **D.** Standard RIs can be exchanged for any family at no cost

<details><summary>Show answer</summary>

**Answer: A**

Standard RIs are tied to a family but can be resold. Convertible RIs allow exchanges between families.

</details>

### C4-065 · scenario · session 9

A company uses EC2, Fargate and Lambda, and expects the mix to change over 3 years. It wants the deepest discount that still follows usage across all three. Which is BEST?

- **A.** Standard RIs for each instance type
- **B.** A 3-year Compute Savings Plan
- **C.** Spot for all workloads
- **D.** EC2 Instance Savings Plans for one family

<details><summary>Show answer</summary>

**Answer: B**

Only Compute Savings Plans cover EC2, Fargate and Lambda while allowing changes in family, Region and service.

</details>

### C4-066 · direct · session 9

Which TWO statements about EC2 Instance Savings Plans are TRUE? (Choose TWO.)

- **A.** They allow changes of size and OS within that family and Region
- **B.** They apply to a specific instance family in a chosen Region
- **C.** They require Dedicated Hosts
- **D.** They apply in all Regions automatically
- **E.** They apply to Lambda

<details><summary>Show answer</summary>

**Answer: A, B**

EC2 Instance Savings Plans are tied to a family and Region but flexible on size, OS and tenancy. Compute Savings Plans are broader.

</details>

### C4-067 · calculation · session 9

A batch job needs 400 instance-hours per day. On-Demand costs $0.40/hour and Spot averages 75% less. About 10% of Spot work is lost to interruptions and must be rerun on Spot. What is the approximate daily Spot cost?

- **A.** About $44
- **B.** About $16
- **C.** $40
- **D.** $160

<details><summary>Show answer</summary>

**Answer: A**

Spot price = $0.10/hour. With 10% rework you need about 440 instance-hours × $0.10 ≈ $44, still far below $160 On-Demand.

</details>

### C4-068 · scenario · session 9

A licence requires that the software runs on the same physical server for 90 days and is counted per physical core. Which option is REQUIRED?

- **A.** Compute Savings Plans on shared tenancy
- **B.** Dedicated Instances
- **C.** Spot Instances
- **D.** Dedicated Hosts with host affinity

<details><summary>Show answer</summary>

**Answer: D**

Dedicated Hosts give core/socket visibility and host affinity for licence rules. Dedicated Instances don't guarantee the same host.

</details>

### C4-069 · tricky · session 9

A team picks r6i instances for a CPU-bound video transcoding service because they're 'the most powerful'. CPU is at 95% and memory at 15%. What should the architect recommend?

- **A.** Keep R because memory headroom is good
- **B.** Move to a compute optimised family (C) sized for vCPU needs
- **C.** Move to a bigger R instance
- **D.** Move to a storage optimised family

<details><summary>Show answer</summary>

**Answer: B**

Pick the family that matches the bottleneck. CPU-bound with low memory use means C family. Compute Optimizer would also flag this.

</details>

### C4-070 · scenario · session 9

An Auto Scaling group must keep at least 4 On-Demand instances for the baseline and use Spot for anything above, diversified across several instance types to reduce interruptions. Which feature enables this?

- **A.** Launch configurations with a single instance type
- **B.** A mixed instances policy with an On-Demand base capacity and Spot allocation across multiple types
- **C.** Dedicated Hosts
- **D.** A cluster placement group

<details><summary>Show answer</summary>

**Answer: B**

Mixed instances policies support an On-Demand base plus Spot above it, across instance types and AZs.

</details>

### C4-071 · calculation · session 9

A Graviton instance gives 20% lower price and the same performance as the x86 instance it replaces. A company spends $50,000 a year on x86 instances for this workload. What is the expected yearly saving after migration?

- **A.** $40,000
- **B.** $5,000
- **C.** $20,000
- **D.** $10,000

<details><summary>Show answer</summary>

**Answer: D**

20% × $50,000 = $10,000 per year.

</details>

### C4-095 · scenario · session 10

A company runs a steady container workload 24/7 at about 200 vCPUs and wants the LOWEST cost, while accepting some operational effort. Interruptions aren't acceptable. Which option is BEST?

- **A.** ECS on Fargate Spot
- **B.** ECS on Fargate On-Demand
- **C.** ECS on EC2 instances covered by Savings Plans or RIs
- **D.** Elastic Beanstalk on On-Demand instances

<details><summary>Show answer</summary>

**Answer: C**

For large steady workloads, EC2 capacity with commitment discounts is usually cheapest. Fargate Spot can be interrupted, and Fargate On-Demand costs more per vCPU.

</details>

### C4-096 · scenario · session 10

An application must process jobs from an SQS queue and scale with the number of messages, with no servers to manage, and each job takes up to 2 hours. Which option is BEST?

- **A.** Elastic Beanstalk web server tier
- **B.** A single EC2 instance with cron
- **C.** AWS Lambda
- **D.** ECS tasks on Fargate, scaled on queue depth

<details><summary>Show answer</summary>

**Answer: D**

Lambda's 15-minute limit rules it out for 2-hour jobs. Fargate tasks can run for hours without server management and scale on SQS metrics.

</details>

### C4-097 · tricky · session 10

An EKS cluster uses Fargate profiles. A team asks to install a DaemonSet-based monitoring agent on every node. What is the issue?

- **A.** There's no issue
- **B.** DaemonSets aren't supported on Fargate; use a sidecar or EC2 node groups
- **C.** Fargate supports DaemonSets only in us-east-1
- **D.** DaemonSets need Elastic Beanstalk

<details><summary>Show answer</summary>

**Answer: B**

On Fargate each pod gets its own isolated runtime and there are no nodes you manage, so DaemonSets don't run there.

</details>

### C4-098 · direct · session 10

Which TWO statements about ECS roles are TRUE? (Choose TWO.)

- **A.** The task role is used to pull images
- **B.** Fargate tasks don't need any IAM roles to pull private ECR images
- **C.** The task execution role lets ECS pull images from ECR and write logs
- **D.** Containers should use EC2 instance profile keys stored in the image
- **E.** The task role grants permissions to the application in the container

<details><summary>Show answer</summary>

**Answer: C, E**

Execution role = platform actions; task role = application actions. Keep them separate for least privilege.

</details>

### C4-099 · scenario · session 10

A company wants blue/green deployments for an ECS service behind an ALB, with automatic rollback if new tasks fail health checks. Which approach BEST supports this?

- **A.** Use ECS blue/green deployments (for example with CodeDeploy) with two target groups and health-check-based rollback
- **B.** Delete the old service and create a new one by hand
- **C.** Use a single target group and restart tasks
- **D.** Use an ECR lifecycle policy

<details><summary>Show answer</summary>

**Answer: A**

Blue/green shifts traffic between target groups and rolls back automatically if alarms or health checks fail.

</details>

### C4-100 · calculation · session 10

A service needs 40 vCPUs of containers 24/7. Option A: Fargate at $0.04/vCPU-hour (ignore memory). Option B: EC2 instances with 4 vCPUs at $0.15/hour, needing 11 instances (10% headroom). Which is cheaper per hour and by how much?

- **A.** Fargate, by $0.05/hour
- **B.** Fargate, by $0.25/hour
- **C.** They cost the same
- **D.** EC2, by $0.05/hour

<details><summary>Show answer</summary>

**Answer: A**

Fargate: 40 × $0.04 = $1.60/hour. EC2: 11 × $0.15 = $1.65/hour. Fargate is cheaper by $0.05/hour, because the EC2 option pays for unused headroom.

</details>

### C4-101 · scenario · session 10

A team migrating a monolithic Java app wants to containerise it with minimal infrastructure work, run it across 2 AZs, and avoid learning Kubernetes. Which is the BEST target?

- **A.** Self-managed Docker Swarm on EC2
- **B.** AWS Lambda container images
- **C.** Amazon EKS with managed node groups
- **D.** Amazon ECS on Fargate behind an ALB, with tasks spread across 2 AZs

<details><summary>Show answer</summary>

**Answer: D**

ECS on Fargate is the simplest managed container path, and services spread tasks across AZs automatically.

</details>

### C4-102 · tricky · session 10

Which statement about Elastic Beanstalk is FALSE?

- **A.** It can create load-balanced, auto-scaled environments
- **B.** It can deploy Docker containers
- **C.** Elastic Beanstalk prevents you from accessing the EC2 instances it creates
- **D.** It supports a worker tier fed by SQS

<details><summary>Show answer</summary>

**Answer: C**

Beanstalk resources are yours, and you keep full access to the instances.

</details>

### C4-103 · scenario · session 10

An EKS cluster must scale nodes automatically based on pending pods, choose suitable instance types, and minimise node management. Which option fits BEST?

- **A.** A cluster placement group
- **B.** Elastic Beanstalk worker tier
- **C.** Manually add EC2 instances
- **D.** EKS Auto Mode (or Karpenter) for node provisioning

<details><summary>Show answer</summary>

**Answer: D**

EKS Auto Mode / Karpenter provisions right-sized nodes from pending pod requirements, with little management.

</details>

### C4-104 · calculation · session 10

An ECS service has desired count 6 tasks spread evenly across 3 AZs. One AZ fails. How many tasks keep running immediately, and what will the service do?

- **A.** 3 running; the service waits for the AZ
- **B.** 4 running; the service launches 2 replacements in the healthy AZs
- **C.** 0 running until the AZ recovers
- **D.** 6 running; nothing happens

<details><summary>Show answer</summary>

**Answer: B**

2 tasks per AZ: losing one AZ leaves 4. The service scheduler then replaces the 2 missing tasks in the remaining AZs.

</details>

### C4-105 · scenario · session 10

A company wants to stop deploying container images with critical vulnerabilities to production. Which approach BEST enforces this?

- **A.** Use larger Fargate tasks
- **B.** Enable ECR enhanced scanning and gate the CI/CD pipeline on scan findings before deploying
- **C.** Run containers as root
- **D.** Store images in S3

<details><summary>Show answer</summary>

**Answer: B**

Scanning images in ECR and blocking promotion on critical findings stops vulnerable images from reaching production.

</details>

### C4-106 · direct · session 10

Which TWO choices correctly match workload to compute? (Choose TWO.)

- **A.** Static website files → Amazon EKS
- **B.** Storing container images → Amazon ECS
- **C.** Event-driven code that runs for under 15 minutes → AWS Lambda
- **D.** Existing Kubernetes workloads → Amazon EKS
- **E.** Long-running containers needing host kernel tweaks → AWS Fargate

<details><summary>Show answer</summary>

**Answer: C, D**

Lambda suits short event-driven code; EKS suits Kubernetes. Fargate doesn't allow host tweaks, ECS doesn't store images, and static sites belong in S3.

</details>

### C4-111 · scenario · session 8

A stateful legacy app must run on a single EC2 instance (no clustering). Management wants automatic recovery if the underlying host fails, with the same private IP, instance ID and EBS volumes. Which feature BEST meets this?

- **A.** Hibernation
- **B.** EC2 automatic instance recovery (simplified/auto recovery via CloudWatch status checks)
- **C.** A second Elastic IP
- **D.** A spread placement group

<details><summary>Show answer</summary>

**Answer: B**

Instance recovery moves the instance to new hardware, keeping its instance ID, private IPs, Elastic IPs and EBS data.

</details>

### C4-115 · calculation · session 9

A company commits to a Compute Savings Plan of $10/hour. In one quiet hour, its eligible usage priced at Savings Plan rates totals only $7, and it has no other usage. How much is billed for that hour?

- **A.** $3
- **B.** $17
- **C.** $10
- **D.** $7

<details><summary>Show answer</summary>

**Answer: C**

The hourly commitment is billed in full whether or not it's used: you pay $10, and $3 of commitment is wasted. That's why you should commit only to your steady baseline.

</details>

### C4-118 · scenario · session 10

A web app runs on ECS Fargate across 2 AZs. It stores user uploads on the task's local ephemeral storage, and users report missing files after deployments. What is the BEST fix?

- **A.** Pin all tasks to one AZ
- **B.** Store uploads in Amazon S3 or mount Amazon EFS for shared persistent storage
- **C.** Increase Fargate ephemeral storage
- **D.** Disable deployments

<details><summary>Show answer</summary>

**Answer: B**

Task storage is ephemeral and per-task. Shared persistent data belongs in S3 or EFS.

</details>

### C4-119 · tricky · session 10

An exam option recommends 'Elastic Beanstalk worker environment' for a public REST API that must answer HTTP requests within 200 ms. Why is this a poor choice?

- **A.** Worker environments need Kubernetes
- **B.** Worker environments only run Java
- **C.** Worker environments can't scale
- **D.** Worker environments process SQS messages in the background and don't serve public HTTP requests

<details><summary>Show answer</summary>

**Answer: D**

Public request/response APIs belong in the web server tier. The worker tier is for asynchronous jobs.

</details>

### C4-120 · scenario · session 10

A team needs to run a nightly 30-minute containerised batch job on a schedule with no servers to manage and no always-on cost. Which is BEST?

- **A.** An EKS cluster with managed node groups running 24/7
- **B.** Elastic Beanstalk web tier
- **C.** An always-on ECS service with 1 task on EC2
- **D.** An EventBridge Scheduler rule that runs an ECS task on Fargate

<details><summary>Show answer</summary>

**Answer: D**

Scheduled Fargate tasks run only when needed and need no server management.

</details>
