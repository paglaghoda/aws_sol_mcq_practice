from qlib import Q, chapter, session
chapter(4)

# ---------------- Session 8: EC2, AMIs, key pairs, user data, SGs, metadata, Elastic IP
session(8)
Q("E","direct","What does an Amazon Machine Image (AMI) provide?",
 ["The template (OS, software, configuration) used to launch an EC2 instance","A virtual network for instances","A load balancer configuration","An IAM role for EC2"],
 "An AMI contains the root volume template, launch permissions and block device mapping.")
Q("E","direct","Where do you place a script that should run automatically when an instance first boots?",
 ["User data","Instance metadata","Security group","Key pair"],
 "User data scripts run as root on first boot by default, for example to install Apache.")
Q("E","direct","Which IP address is used to reach the instance metadata service from inside an EC2 instance?",
 ["169.254.169.254","127.0.0.1","10.0.0.1","192.168.0.1"],
 "The link-local address 169.254.169.254 serves instance metadata and user data.")
Q("E","direct","What happens to an instance's auto-assigned public IPv4 address when the instance is stopped and started?",
 ["It changes","It stays the same","It becomes an Elastic IP","It's removed permanently and no public IP is assigned"],
 "Auto-assigned public IPs are released on stop and a new one is assigned on start. Use an Elastic IP for a fixed address.")
Q("E","direct","What is an Elastic IP address?",
 ["A static public IPv4 address you allocate to your account and can remap between instances","A private IP inside a VPC","An IPv6 range","A DNS name for a load balancer"],
 "Elastic IPs stay with your account until released and can be moved between instances quickly.")
Q("E","direct","Security groups are:",
 ["Stateful and support allow rules only","Stateless and support allow and deny rules","Stateful and support deny rules only","Applied at the subnet level"],
 "Return traffic is automatically allowed (stateful), and you can only write allow rules. NACLs are stateless and support deny.")
Q("E","direct","Which part of a key pair does AWS store?",
 ["The public key","The private key","Both keys","Neither key"],
 "AWS keeps the public key and places it on the instance. You download the private key once and must keep it safe.")
Q("E","direct","Which EC2 instance state means you are no longer charged for instance usage and the instance can't be restarted?",
 ["Terminated","Stopped","Pending","Stopping"],
 "A terminated instance is permanently deleted. A stopped instance can be started again (EBS storage is still charged).")
Q("E","direct","Which feature saves an instance's in-memory (RAM) state to its EBS root volume so it resumes where it left off?",
 ["Hibernate","Stop","Reboot","Terminate"],
 "Hibernation writes RAM to the encrypted EBS root volume and restores it on start.")
Q("E","direct","What does a reboot do to an instance's public IPv4 address?",
 ["Keeps it","Changes it","Converts it to an Elastic IP","Removes it"],
 "A reboot keeps the instance on the same host with the same IPs. Only stop/start releases the public IP.")
Q("E","direct","AMIs are scoped to:",
 ["A single Region","All Regions globally","A single AZ","A single VPC"],
 "AMIs are Regional. Copy an AMI to another Region to launch instances there.")
Q("E","direct","Which TWO are required choices when launching an EC2 instance? (Choose TWO.)",
 ["An AMI","An instance type","An Elastic IP","A placement group","A load balancer"],
 "Every launch needs an AMI and an instance type. Elastic IPs, placement groups and load balancers are optional.", k=2)
Q("E","direct","Which feature lets you connect to a Linux instance through the browser using IAM, without managing SSH keys yourself?",
 ["EC2 Instance Connect","Elastic IP","User data","Placement groups"],
 "EC2 Instance Connect pushes a short-lived SSH key based on IAM permissions.")
Q("M","scenario","A web server's public IP keeps changing after maintenance stop/starts, which breaks a partner's firewall allow-list. What is the simplest fix?",
 ["Allocate an Elastic IP and associate it with the instance","Reboot instead of stopping, forever","Use the private IP in the firewall","Enable hibernation"],
 "An Elastic IP stays the same across stop/start.")
Q("M","scenario","A database tier must accept MySQL traffic only from the web servers, which scale in and out and change IPs. What is the BEST security group rule on the database?",
 ["Allow TCP 3306 with the source set to the web tier's security group","Allow TCP 3306 from 0.0.0.0/0","Allow TCP 3306 from each web server's current IP","Allow all traffic from the VPC CIDR"],
 "Referencing the web tier's security group automatically covers any instance in that group, whatever its IP.")
Q("M","scenario","An application on EC2 must stop SSRF attacks from stealing role credentials through the metadata service. What should be configured?",
 ["Require IMDSv2 (session tokens) on the instance","Disable the instance profile","Use a larger instance type","Assign an Elastic IP"],
 "IMDSv2 needs a session token obtained with a PUT request, which blocks most SSRF-based credential theft.")
Q("M","scenario","A company needs to launch identical, preconfigured web servers in seconds during scale-out events. Installing software through user data takes 10 minutes. What is the BEST approach?",
 ["Create a golden AMI with the software pre-installed and launch from it","Use a larger instance type","Run user data twice","Use instance store volumes"],
 "Baking software into an AMI removes long boot-time installs.")
Q("M","scenario","A team needs to run the same configured server in another Region for disaster recovery. What must they do with their custom AMI?",
 ["Copy the AMI to the target Region","Nothing; AMIs are global","Share the AMI with another account","Convert the AMI to a snapshot"],
 "AMIs are Regional, so copy the AMI to launch it elsewhere.")
Q("M","tricky","An exam option suggests 'add a deny rule to the security group to block a malicious IP'. Why is this wrong?",
 ["Security groups only support allow rules; use a network ACL deny rule","Security groups only work on IPv6","Deny rules must be in user data","Security groups can't reference IPs"],
 "To explicitly block an IP, use a NACL (stateless, supports deny) or AWS WAF.")
Q("M","scenario","A developer lost the private key file for a Linux EC2 instance. The instance has the SSM agent and an instance profile with Session Manager permissions. What is the FASTEST way to regain shell access?",
 ["Connect with AWS Systems Manager Session Manager","Ask AWS Support for the private key","Terminate the instance","Create a new key pair and attach it to the running instance from the console"],
 "Session Manager gives shell access through IAM without SSH keys or an open port 22. AWS never has your private key.")
Q("M","direct","Which TWO statements about Elastic IP addresses are TRUE? (Choose TWO.)",
 ["You're charged for an Elastic IP whether or not it's attached to a running instance","By default each account can have 5 Elastic IPs per Region","Elastic IPs are global across Regions","Elastic IPs change when the instance stops","Elastic IPs are free when attached"],
 "Since February 2024 all public IPv4 addresses cost money, attached or not. The default quota is 5 per Region, and EIPs are Regional.", k=2)
Q("M","scenario","In the café lab, the Apache test page doesn't load in the browser from the instance's public IP, although Apache is running. What is the MOST likely cause?",
 ["The security group doesn't allow inbound TCP 80","The AMI doesn't support HTTP","The instance needs an Elastic IP","IMDSv2 is enabled"],
 "Inbound HTTP must be allowed in the security group. A timeout usually means a missing rule.")
Q("M","calculation","An Elastic IP costs $0.005 per hour. A company keeps 4 Elastic IPs allocated all month (720 hours), whether in use or not. What is the monthly cost?",
 ["$14.40","$3.60","$0","$28.80"],
 "4 × $0.005 × 720 = $14.40.")
Q("H","scenario","A web application needs a highly available, fixed entry point. A junior engineer proposes moving an Elastic IP to a standby instance with a script when the primary fails. Which design is BETTER?",
 ["Run instances across multiple AZs behind an Application Load Balancer, using DNS (Route 53 alias) for the entry point","Use two Elastic IPs on one instance","Use a larger instance with an Elastic IP","Use a placement group with an Elastic IP"],
 "Load balancers across AZs give built-in health checks and automatic failover. Remapping Elastic IPs with scripts is fragile and slow.")
Q("H","tricky","An EC2 instance in a public subnet has a security group allowing inbound TCP 443 from 0.0.0.0/0, and no outbound rules except the default. A client connects on 443. Is the response traffic allowed out?",
 ["Yes, security groups are stateful, so return traffic is allowed automatically","No, an outbound rule for the client's port is required","Only if the NACL is stateful","Only if the instance has an Elastic IP"],
 "Security groups track connections, so responses to allowed inbound traffic are permitted. (NACLs are stateless and need explicit rules both ways.)")
Q("H","scenario","A company must encrypt the root volume of instances launched from an unencrypted AMI it owns. Which approach works?",
 ["Copy the AMI with encryption enabled (or turn on EBS encryption by default) and launch from the encrypted copy","Enable encryption on the running instance's volume in place","Add an encrypted user data script","Assign a KMS key to the security group"],
 "Copying an AMI with encryption creates encrypted snapshots. EBS encryption by default also encrypts new volumes. Existing volumes can't be encrypted in place.")
Q("H","direct","Which TWO statements about user data are TRUE? (Choose TWO.)",
 ["By default, user data scripts run only on the first boot","User data runs with root privileges","User data is encrypted and safe for passwords","User data can be at most 1 MB","User data runs on every reboot by default"],
 "User data runs once as root by default and is limited to 16 KB. It can be read from metadata, so never put secrets in it.", k=2)
Q("H","scenario","An app on EC2 gets temporary credentials via instance metadata. A security review shows that IMDSv1 is still enabled. The team wants to enforce IMDSv2 on all NEW instances across the account with the least effort. What should they do?",
 ["Set the account-level default for instance metadata to require IMDSv2 (or use an SCP/IAM condition on ec2:MetadataHttpTokens)","Modify each AMI","Disable instance profiles","Remove the 169.254.169.254 route"],
 "Account defaults plus a condition requiring ec2:MetadataHttpTokens = required enforce IMDSv2 at launch.")
Q("H","tricky","A company stops an EBS-backed instance overnight to save money. Which charges continue while it's stopped?",
 ["EBS volume storage and any Elastic IPs or public IPv4 addresses allocated","Instance hourly compute charges","No charges at all","Only data transfer charges"],
 "Stopped instances don't incur compute charges, but attached EBS volumes and allocated public IPv4 / Elastic IPs are still billed.")
Q("H","scenario","An application needs one static public IPv4 per instance for licensing. Instances are in an Auto Scaling group. Which approach BEST maintains the static IPs when instances are replaced?",
 ["Allocate a pool of Elastic IPs and use a lifecycle hook or launch script to associate a free EIP on launch","Use auto-assigned public IPs","Use the instance's private IP","Put the instances in a cluster placement group"],
 "Elastic IPs can be reassociated automatically to replacement instances. Auto-assigned IPs change.")
Q("H","scenario","An engineer needs to give another AWS account permission to launch instances from a private AMI encrypted with a customer managed KMS key. Which TWO steps are required? (Choose TWO.)",
 ["Share the AMI (modify launch permissions) with the other account","Grant the other account permission to use the KMS key","Make the AMI public","Copy the AMI to every Region","Share the root user credentials"],
 "Sharing an encrypted AMI needs both the launch permission and access to the KMS key used to encrypt its snapshots.", k=2)
Q("H","calculation","Auto-assigned public IPv4 addresses cost $0.005 per hour. A company runs 30 instances with public IPs 24/7. By moving 25 of them behind a load balancer in private subnets (no public IPs), how much do they save per month on IPv4 charges (720 hours)?",
 ["$90","$108","$18","$0"],
 "25 × $0.005 × 720 = $90 saved. The other 5 still cost $18.")
Q("H","tricky","A question asks for the MOST secure way to give administrators shell access to private-subnet instances that have no public IPs and no inbound rules. Which is BEST?",
 ["AWS Systems Manager Session Manager","A bastion host with port 22 open to 0.0.0.0/0","Elastic IPs on every instance","Storing private keys in S3"],
 "Session Manager needs no open inbound ports, bastion or keys, and access is logged and controlled by IAM.")
Q("H","scenario","After stop/start, an instance's application fails because it read its public IP once from metadata at install time and saved it in a config file. What is the BEST long-term fix?",
 ["Read the current IP from instance metadata at runtime (or use a stable DNS name / Elastic IP)","Never stop the instance","Use hibernation","Increase the instance size"],
 "Applications should look up dynamic values from metadata at runtime or use stable endpoints.")
Q("M","direct","Which TWO statements about EC2 key pairs are TRUE? (Choose TWO.)",
 ["Key pairs are Regional","If you lose the private key, AWS can't recover it","AWS emails the private key on request","Key pairs are required for Session Manager","The private key is stored in the AMI"],
 "Key pairs are per Region, and AWS keeps only the public key.", k=2)

# ---------------- Session 9: instance types, pricing, placement groups
session(9)
Q("E","direct","Which instance family is optimised for compute-intensive workloads such as batch processing and media transcoding?",
 ["C (compute optimised)","R (memory optimised)","I (storage optimised)","T (burstable)"],
 "C instances have a high ratio of vCPU to memory.")
Q("E","direct","Which instance family is BEST for in-memory databases and large in-memory caches?",
 ["R / X (memory optimised)","C (compute optimised)","T (burstable)","D (dense storage)"],
 "Memory optimised families have a high memory-to-vCPU ratio.")
Q("E","direct","T-family instances such as t3.micro are designed for:",
 ["Workloads with low baseline CPU that occasionally burst","Constant 100% CPU workloads","GPU training","High sequential disk throughput"],
 "Burstable instances earn CPU credits while idle and spend them during bursts.")
Q("E","direct","Which pricing option offers the LARGEST discount but can be interrupted with a two-minute warning?",
 ["Spot Instances","Reserved Instances","Savings Plans","On-Demand Instances"],
 "Spot uses spare capacity at up to 90% off, but AWS can reclaim it with a 2-minute notice.")
Q("E","direct","Which pricing option requires no commitment and is billed per second (Linux) for the time instances run?",
 ["On-Demand","Reserved Instances","Savings Plans","Dedicated Hosts with a 3-year term"],
 "On-Demand is pay-as-you-go with no commitment.")
Q("E","direct","Which option lets you use existing per-socket or per-core software licences on dedicated physical servers?",
 ["Dedicated Hosts","Spot Instances","Savings Plans","On-Demand shared tenancy"],
 "Dedicated Hosts give visibility of sockets and cores for bring-your-own-licence (BYOL).")
Q("E","direct","Which placement group packs instances close together in one AZ for the lowest network latency?",
 ["Cluster","Spread","Partition","Regional"],
 "Cluster placement groups suit HPC and tightly coupled workloads.")
Q("E","direct","What is the maximum number of running instances per AZ in a spread placement group?",
 ["7","3","10","Unlimited"],
 "Spread groups place each instance on distinct hardware, with a limit of 7 per AZ per group.")
Q("E","direct","What does the 'g' in an instance type such as m7g.large indicate?",
 ["AWS Graviton (Arm-based) processor","GPU accelerated","General purpose only","Gen 2 networking"],
 "'g' means Graviton, which gives better price-performance for many workloads.")
Q("E","direct","Which Savings Plan applies to EC2, AWS Fargate and AWS Lambda usage?",
 ["Compute Savings Plans","EC2 Instance Savings Plans","Standard Reserved Instances","Convertible Reserved Instances"],
 "Compute Savings Plans are the most flexible: any family, size, Region, OS, plus Fargate and Lambda.")
Q("E","direct","Which TWO are valid Reserved Instance term lengths? (Choose TWO.)",
 ["1 year","3 years","6 months","5 years","1 month"],
 "Standard and Convertible RIs come in 1-year or 3-year terms.", k=2)
Q("E","direct","Which tool recommends right-sized EC2 instance types based on utilisation metrics?",
 ["AWS Compute Optimizer","AWS Artifact","IAM Access Analyzer","Amazon Macie"],
 "Compute Optimizer analyses CloudWatch metrics to recommend better-fitting instance types.")
Q("E","direct","In the instance type c5ad.8xlarge, what does the 'd' indicate?",
 ["Local NVMe instance store disks","Dedicated tenancy","Deep learning accelerator","Double memory"],
 "Here 'a' = AMD processor and 'd' = local NVMe instance storage.")
Q("M","scenario","A company runs a steady production web tier 24/7 and expects to keep it for 3 years, but may switch instance families as new generations launch. Which pricing option gives a large discount with family flexibility?",
 ["Convertible Reserved Instances or a Compute Savings Plan","Standard Reserved Instances for one family","Spot Instances","On-Demand Instances"],
 "Convertible RIs and Compute Savings Plans allow family changes while keeping a commitment discount.")
Q("M","scenario","A genomics pipeline runs thousands of independent jobs that checkpoint progress. Jobs can restart if interrupted. Cost is the main concern. Which option is BEST?",
 ["Spot Instances","Dedicated Hosts","Standard Reserved Instances","On-Demand only"],
 "Fault-tolerant, interruptible, flexible work is the classic Spot case.")
Q("M","scenario","A Cassandra cluster must be rack-aware so that a rack failure affects only one group of nodes. Which placement group fits?",
 ["Partition","Cluster","Spread","None"],
 "Partition placement groups spread groups of instances across separate racks and expose partition numbers to the application.")
Q("M","scenario","A company runs 3 critical domain controllers that must never share underlying hardware. Which placement strategy is BEST?",
 ["Spread placement group","Cluster placement group","Partition placement group with 1 partition","Dedicated Hosts on one host"],
 "Spread groups put each instance on distinct hardware, which suits a small number of critical instances.")
Q("M","tricky","A team puts its web tier in a cluster placement group 'for high availability'. What is the problem?",
 ["Cluster groups are in a single AZ and close together, which increases the impact of a failure","Cluster groups can't run web servers","Cluster groups are limited to 2 instances","Cluster groups cost extra per hour"],
 "Cluster placement is for low-latency performance, not HA. A single AZ or rack issue can affect them all.")
Q("M","direct","Which TWO workloads are poor fits for Spot Instances? (Choose TWO.)",
 ["A primary production database","A payment transaction processor that must complete without interruption","Stateless batch image rendering","CI/CD build agents that can retry","Big data analytics with checkpointing"],
 "Spot can be interrupted, so it doesn't suit stateful or must-complete work.", k=2)
Q("M","scenario","A company must make sure capacity for 20 m5.xlarge instances is always available in one AZ for disaster recovery, without a long-term commitment. Which option fits?",
 ["On-Demand Capacity Reservations","Spot Instances","Compute Savings Plans","Spot Fleet"],
 "Capacity Reservations guarantee capacity in a specific AZ and can be cancelled at any time. Savings Plans give discounts but don't reserve capacity.")
Q("M","calculation","An instance costs $0.20/hour On-Demand. A 3-year Standard RI gives 60% off. What is the effective hourly price with the RI?",
 ["$0.08","$0.12","$0.06","$0.14"],
 "$0.20 × (1 − 0.60) = $0.08 per hour.")
Q("M","calculation","A Spot price is 70% below the On-Demand price of $0.50/hour. How much does 1,000 instance-hours cost on Spot?",
 ["$150","$350","$500","$70"],
 "Spot = $0.50 × 0.30 = $0.15/hour; × 1,000 = $150.")
Q("M","tricky","A company wants Dedicated Instances so its instances don't share hardware with other AWS customers, but has no licensing need to see sockets or cores. Which option is the closest fit?",
 ["Dedicated Instances","Dedicated Hosts","Spot Instances","Capacity Reservations"],
 "Dedicated Instances give hardware isolation without host-level visibility or control. Dedicated Hosts add BYOL visibility, usually at higher cost.")
Q("M","scenario","A web app's load is steady at 10 instances all day, with peaks to 30 for a few hours. Which purchasing mix is MOST cost-effective while staying reliable?",
 ["Commit (RI/Savings Plan) for the 10 baseline instances and use On-Demand or Spot for the peaks with Auto Scaling","Buy RIs for 30 instances","Use only Spot for all 30","Use only On-Demand"],
 "Cover the steady baseline with commitments and the variable peaks with flexible capacity.")
Q("H","calculation","A company runs 10 instances 24/7 at $0.10/hour On-Demand. A 1-year Savings Plan gives 40% off committed usage. What is the yearly saving? (Use 8,760 hours/year.)",
 ["$3,504","$5,256","$8,760","$350.40"],
 "On-Demand yearly = 10 × 0.10 × 8,760 = $8,760. Saving = 40% × $8,760 = $3,504.")
Q("H","calculation","A workload needs 1,000 vCPU-hours per day. Option A: c-type instances with 16 vCPUs at $0.68/hour. Option B: m-type instances with 16 vCPUs at $0.77/hour. The workload is CPU-bound and memory needs are low. What is the daily cost difference?",
 ["Option A saves about $5.63 per day","Option B saves about $5.63 per day","They cost the same","Option A saves about $0.09 per day"],
 "1,000 ÷ 16 = 62.5 instance-hours. A = 62.5 × 0.68 = $42.50; B = 62.5 × 0.77 = $48.13. A saves about $5.63 per day.")
Q("H","calculation","A spread placement group is used across 3 AZs. What is the maximum number of running instances the group can hold?",
 ["21","7","3","Unlimited"],
 "Spread groups allow 7 instances per AZ: 3 × 7 = 21.")
Q("H","scenario","An HPC application needs the lowest latency between 50 instances AND must keep running if one AZ fails. Which design BEST balances both?",
 ["Two cluster placement groups in two AZs, with the application able to fail over between them","One cluster placement group spanning three AZs","A spread placement group of 50 instances in one AZ","A partition group with 1 partition"],
 "A cluster group can't span AZs. For both low latency and AZ resilience, use a cluster in each AZ with failover. A spread group allows only 7 per AZ.")
Q("H","tricky","A company bought Standard RIs for m5.large in us-east-1 but now wants to move to m7g instances. What is TRUE?",
 ["Standard RIs can't change instance family; they can be sold on the RI Marketplace, whereas Convertible RIs could be exchanged","Standard RIs automatically convert to the new family","Standard RIs can be exchanged for any family at no cost","RIs can be cancelled for a full refund"],
 "Standard RIs are tied to a family but can be resold. Convertible RIs allow exchanges between families.")
Q("H","scenario","A company uses EC2, Fargate and Lambda, and expects the mix to change over 3 years. It wants the deepest discount that still follows usage across all three. Which is BEST?",
 ["A 3-year Compute Savings Plan","EC2 Instance Savings Plans for one family","Standard RIs for each instance type","Spot for all workloads"],
 "Only Compute Savings Plans cover EC2, Fargate and Lambda while allowing changes in family, Region and service.")
Q("H","direct","Which TWO statements about EC2 Instance Savings Plans are TRUE? (Choose TWO.)",
 ["They apply to a specific instance family in a chosen Region","They allow changes of size and OS within that family and Region","They apply to Lambda","They apply in all Regions automatically","They require Dedicated Hosts"],
 "EC2 Instance Savings Plans are tied to a family and Region but flexible on size, OS and tenancy. Compute Savings Plans are broader.", k=2)
Q("H","calculation","A batch job needs 400 instance-hours per day. On-Demand costs $0.40/hour and Spot averages 75% less. About 10% of Spot work is lost to interruptions and must be rerun on Spot. What is the approximate daily Spot cost?",
 ["About $44","$40","$160","About $16"],
 "Spot price = $0.10/hour. With 10% rework you need about 440 instance-hours × $0.10 ≈ $44, still far below $160 On-Demand.")
Q("H","scenario","A licence requires that the software runs on the same physical server for 90 days and is counted per physical core. Which option is REQUIRED?",
 ["Dedicated Hosts with host affinity","Dedicated Instances","Spot Instances","Compute Savings Plans on shared tenancy"],
 "Dedicated Hosts give core/socket visibility and host affinity for licence rules. Dedicated Instances don't guarantee the same host.")
Q("H","tricky","A team picks r6i instances for a CPU-bound video transcoding service because they're 'the most powerful'. CPU is at 95% and memory at 15%. What should the architect recommend?",
 ["Move to a compute optimised family (C) sized for vCPU needs","Move to a bigger R instance","Move to a storage optimised family","Keep R because memory headroom is good"],
 "Pick the family that matches the bottleneck. CPU-bound with low memory use means C family. Compute Optimizer would also flag this.")
Q("H","scenario","An Auto Scaling group must keep at least 4 On-Demand instances for the baseline and use Spot for anything above, diversified across several instance types to reduce interruptions. Which feature enables this?",
 ["A mixed instances policy with an On-Demand base capacity and Spot allocation across multiple types","Launch configurations with a single instance type","A cluster placement group","Dedicated Hosts"],
 "Mixed instances policies support an On-Demand base plus Spot above it, across instance types and AZs.")
Q("H","calculation","A Graviton instance gives 20% lower price and the same performance as the x86 instance it replaces. A company spends $50,000 a year on x86 instances for this workload. What is the expected yearly saving after migration?",
 ["$10,000","$20,000","$5,000","$40,000"],
 "20% × $50,000 = $10,000 per year.")

# ---------------- Session 10: containers
session(10)
Q("E","direct","Which AWS service is a managed registry for storing container images?",
 ["Amazon ECR","Amazon ECS","Amazon EKS","AWS Fargate"],
 "Elastic Container Registry stores, scans and serves Docker/OCI images.")
Q("E","direct","Which AWS service runs managed Kubernetes clusters?",
 ["Amazon EKS","Amazon ECS","AWS Elastic Beanstalk","Amazon ECR"],
 "Elastic Kubernetes Service runs the Kubernetes control plane for you.")
Q("E","direct","Which service runs containers without you managing servers or clusters of EC2 instances?",
 ["AWS Fargate","Amazon EC2","AWS Outposts","Amazon EBS"],
 "Fargate is serverless compute for ECS and EKS.")
Q("E","direct","In Amazon ECS, which object describes the container image, CPU, memory and ports for a task?",
 ["Task definition","Service","Cluster","Capacity provider"],
 "A task definition is the JSON blueprint for running one or more containers.")
Q("E","direct","In Amazon ECS, which object keeps a desired number of tasks running and can register them with a load balancer?",
 ["Service","Task definition","Container instance","Repository"],
 "An ECS service maintains the desired count and replaces failed tasks.")
Q("E","direct","Who manages the Kubernetes control plane in Amazon EKS?",
 ["AWS, running it across multiple AZs","The customer, on EC2","Nobody; EKS has no control plane","AWS Support on request"],
 "EKS runs a highly available control plane across three AZs.")
Q("E","direct","Which service lets you upload application code and automatically handles provisioning, load balancing and scaling?",
 ["AWS Elastic Beanstalk","Amazon ECR","Amazon EKS","AWS Outposts"],
 "Elastic Beanstalk is a PaaS that creates the environment for you.")
Q("E","direct","Compared with virtual machines, containers:",
 ["Share the host OS kernel and start in seconds","Each include a full guest OS","Can't run on AWS","Require Dedicated Hosts"],
 "Containers package an app and its dependencies but share the host kernel, so they're lightweight.")
Q("E","direct","Which TWO launch types / compute options can run Amazon ECS tasks? (Choose TWO.)",
 ["EC2 instances","AWS Fargate","Amazon S3","AWS Glue","Amazon RDS"],
 "ECS tasks run on EC2 container instances or on Fargate.", k=2)
Q("E","direct","In Elastic Beanstalk, which environment tier is meant for background jobs that pull work from an Amazon SQS queue?",
 ["Worker environment","Web server environment","Container environment","Batch tier"],
 "Worker environments process messages from an SQS queue. Web server environments serve HTTP requests.")
Q("E","direct","Which ECS role is used by the ECS agent to pull images from ECR and send logs to CloudWatch?",
 ["Task execution role","Task role","Instance profile of the load balancer","Service-linked role for EKS"],
 "The task execution role gives the platform permissions to start the task.")
Q("E","direct","Which ECS role is used by the application code inside the container to call AWS services such as S3?",
 ["Task role","Task execution role","EC2 key pair","Elastic Beanstalk instance profile"],
 "The task role gives the app its own permissions, separate from the execution role.")
Q("E","direct","Which feature of Amazon ECR helps find known software vulnerabilities in images?",
 ["Image scanning","Lifecycle hooks","Placement groups","Hibernation"],
 "ECR supports basic and enhanced (Inspector-based) image scanning.")
Q("M","scenario","A team already runs Kubernetes on premises with Helm charts and kubectl scripts. They want to move to AWS with minimal changes. Which service is BEST?",
 ["Amazon EKS","Amazon ECS","AWS Elastic Beanstalk","AWS Lambda"],
 "EKS is upstream-compatible Kubernetes, so existing manifests and tooling keep working.")
Q("M","scenario","A small team is building a new containerised microservice and has no one to patch or scale servers. Which option requires the LEAST operational overhead?",
 ["Amazon ECS on AWS Fargate","Amazon ECS on EC2","Self-managed Docker on EC2","Amazon EKS with self-managed nodes"],
 "Fargate removes server management. ECS is simpler to operate than Kubernetes for a new service.")
Q("M","scenario","Containers need a custom kernel module and GPU drivers installed on the host. Which option is required?",
 ["Amazon ECS (or EKS) on EC2 instances","AWS Fargate","AWS Lambda","Elastic Beanstalk single-container on Fargate"],
 "Fargate doesn't allow host-level customisation, so use EC2-backed capacity.")
Q("M","tricky","A container in ECS can pull its image but the application gets AccessDenied when reading from DynamoDB. Which role is MOST likely missing permissions?",
 ["The task role","The task execution role","The ECR repository policy","The ALB security group"],
 "Pulling images uses the execution role, which works. App calls use the task role, which lacks DynamoDB access.")
Q("M","scenario","A developer wants to deploy a PHP web app quickly, with AWS handling the load balancer and Auto Scaling, but still wants access to the EC2 instances. Which service fits BEST?",
 ["AWS Elastic Beanstalk","AWS Fargate","Amazon EKS","Amazon S3 static website hosting"],
 "Beanstalk provisions EC2, ELB and Auto Scaling, and you keep full access to the resources.")
Q("M","direct","Which TWO are characteristics of AWS Fargate? (Choose TWO.)",
 ["You pay for vCPU and memory used by tasks or pods","There are no EC2 instances for you to patch","You can SSH into the underlying host","It only works with Amazon ECR images","It requires Reserved Instances"],
 "Fargate is serverless and billed per vCPU and GB used. You can't reach or manage the hosts.", k=2)
Q("M","scenario","An ECS service must run 4 tasks behind an Application Load Balancer and replace unhealthy tasks automatically. What should be configured?",
 ["An ECS service with desired count 4 and an ALB target group","4 standalone RunTask calls","A task definition with 4 containers","An ECR lifecycle policy"],
 "Services keep the desired count, integrate with load balancers and replace failed tasks.")
Q("M","calculation","A Fargate task uses 1 vCPU and 2 GB memory. Assume $0.04 per vCPU-hour and $0.0045 per GB-hour. What does it cost to run 10 such tasks for 100 hours?",
 ["$49","$40","$4.90","$9"],
 "Per task-hour: 1 × 0.04 + 2 × 0.0045 = $0.049. 10 tasks × 100 h × 0.049 = $49.")
Q("M","scenario","A company wants old, untagged images in ECR deleted automatically to control storage cost. What should they configure?",
 ["An ECR lifecycle policy","An S3 lifecycle rule","An ECS task definition revision","An IAM password policy"],
 "ECR lifecycle policies expire images based on age, count or tag status.")
Q("M","tricky","An answer option says 'Use Amazon ECR to run the containers.' Why is this wrong?",
 ["ECR only stores images; ECS, EKS or Fargate run them","ECR only works with Lambda","ECR can't store Docker images","ECR requires Kubernetes"],
 "Registry ≠ orchestrator. ECR is the warehouse; ECS/EKS schedule and run containers.")
Q("H","scenario","A company runs a steady container workload 24/7 at about 200 vCPUs and wants the LOWEST cost, while accepting some operational effort. Interruptions aren't acceptable. Which option is BEST?",
 ["ECS on EC2 instances covered by Savings Plans or RIs","ECS on Fargate Spot","ECS on Fargate On-Demand","Elastic Beanstalk on On-Demand instances"],
 "For large steady workloads, EC2 capacity with commitment discounts is usually cheapest. Fargate Spot can be interrupted, and Fargate On-Demand costs more per vCPU.")
Q("H","scenario","An application must process jobs from an SQS queue and scale with the number of messages, with no servers to manage, and each job takes up to 2 hours. Which option is BEST?",
 ["ECS tasks on Fargate, scaled on queue depth","AWS Lambda","A single EC2 instance with cron","Elastic Beanstalk web server tier"],
 "Lambda's 15-minute limit rules it out for 2-hour jobs. Fargate tasks can run for hours without server management and scale on SQS metrics.")
Q("H","tricky","An EKS cluster uses Fargate profiles. A team asks to install a DaemonSet-based monitoring agent on every node. What is the issue?",
 ["DaemonSets aren't supported on Fargate; use a sidecar or EC2 node groups","DaemonSets need Elastic Beanstalk","Fargate supports DaemonSets only in us-east-1","There's no issue"],
 "On Fargate each pod gets its own isolated runtime and there are no nodes you manage, so DaemonSets don't run there.")
Q("H","direct","Which TWO statements about ECS roles are TRUE? (Choose TWO.)",
 ["The task execution role lets ECS pull images from ECR and write logs","The task role grants permissions to the application in the container","The task role is used to pull images","Containers should use EC2 instance profile keys stored in the image","Fargate tasks don't need any IAM roles to pull private ECR images"],
 "Execution role = platform actions; task role = application actions. Keep them separate for least privilege.", k=2)
Q("H","scenario","A company wants blue/green deployments for an ECS service behind an ALB, with automatic rollback if new tasks fail health checks. Which approach BEST supports this?",
 ["Use ECS blue/green deployments (for example with CodeDeploy) with two target groups and health-check-based rollback","Delete the old service and create a new one by hand","Use a single target group and restart tasks","Use an ECR lifecycle policy"],
 "Blue/green shifts traffic between target groups and rolls back automatically if alarms or health checks fail.")
Q("H","calculation","A service needs 40 vCPUs of containers 24/7. Option A: Fargate at $0.04/vCPU-hour (ignore memory). Option B: EC2 instances with 4 vCPUs at $0.15/hour, needing 11 instances (10% headroom). Which is cheaper per hour and by how much?",
 ["Fargate, by $0.05/hour","EC2, by $0.05/hour","Fargate, by $0.25/hour","They cost the same"],
 "Fargate: 40 × $0.04 = $1.60/hour. EC2: 11 × $0.15 = $1.65/hour. Fargate is cheaper by $0.05/hour, because the EC2 option pays for unused headroom.")
Q("H","scenario","A team migrating a monolithic Java app wants to containerise it with minimal infrastructure work, run it across 2 AZs, and avoid learning Kubernetes. Which is the BEST target?",
 ["Amazon ECS on Fargate behind an ALB, with tasks spread across 2 AZs","Amazon EKS with managed node groups","Self-managed Docker Swarm on EC2","AWS Lambda container images"],
 "ECS on Fargate is the simplest managed container path, and services spread tasks across AZs automatically.")
Q("H","tricky","Which statement about Elastic Beanstalk is FALSE?",
 ["Elastic Beanstalk prevents you from accessing the EC2 instances it creates","It can deploy Docker containers","It can create load-balanced, auto-scaled environments","It supports a worker tier fed by SQS"],
 "Beanstalk resources are yours, and you keep full access to the instances.")
Q("H","scenario","An EKS cluster must scale nodes automatically based on pending pods, choose suitable instance types, and minimise node management. Which option fits BEST?",
 ["EKS Auto Mode (or Karpenter) for node provisioning","Manually add EC2 instances","A cluster placement group","Elastic Beanstalk worker tier"],
 "EKS Auto Mode / Karpenter provisions right-sized nodes from pending pod requirements, with little management.")
Q("H","calculation","An ECS service has desired count 6 tasks spread evenly across 3 AZs. One AZ fails. How many tasks keep running immediately, and what will the service do?",
 ["4 running; the service launches 2 replacements in the healthy AZs","6 running; nothing happens","0 running until the AZ recovers","3 running; the service waits for the AZ"],
 "2 tasks per AZ: losing one AZ leaves 4. The service scheduler then replaces the 2 missing tasks in the remaining AZs.")
Q("H","scenario","A company wants to stop deploying container images with critical vulnerabilities to production. Which approach BEST enforces this?",
 ["Enable ECR enhanced scanning and gate the CI/CD pipeline on scan findings before deploying","Use larger Fargate tasks","Store images in S3","Run containers as root"],
 "Scanning images in ECR and blocking promotion on critical findings stops vulnerable images from reaching production.")
Q("H","direct","Which TWO choices correctly match workload to compute? (Choose TWO.)",
 ["Event-driven code that runs for under 15 minutes → AWS Lambda","Existing Kubernetes workloads → Amazon EKS","Long-running containers needing host kernel tweaks → AWS Fargate","Storing container images → Amazon ECS","Static website files → Amazon EKS"],
 "Lambda suits short event-driven code; EKS suits Kubernetes. Fargate doesn't allow host tweaks, ECS doesn't store images, and static sites belong in S3.", k=2)
Q("M","tricky","A question asks for 'containers with the LEAST operational overhead and no Kubernetes requirement'. Which option should be eliminated FIRST?",
 ["Amazon EKS with self-managed EC2 nodes","Amazon ECS on Fargate","AWS App Runner","Elastic Beanstalk Docker platform"],
 "Self-managed Kubernetes nodes have the most overhead and Kubernetes isn't needed.")

# ---------------- extra mix (sessions 8-10)
session(8)
Q("E","direct","Which EC2 feature lets you add tags such as Name=web-01 to an instance at launch?",
 ["Name and tags in the launch wizard","User data","Placement groups","Key pairs"],
 "Tags are key-value labels used for organisation, cost allocation and automation.")
Q("M","scenario","A company wants every new instance to start Apache automatically after launch, without building a custom AMI. What is the simplest way?",
 ["Add an install-and-start script to user data","Use instance metadata","Attach an Elastic IP","Use a spread placement group"],
 "User data runs on first boot, which is ideal for small bootstrap tasks.")
Q("M","tricky","An instance's application reads http://169.254.169.254/latest/meta-data/iam/security-credentials/ and gets a 401 error. What is the MOST likely reason?",
 ["IMDSv2 is required and the app didn't send a session token","The instance has no public IP","The security group blocks port 80","Metadata only works on Windows"],
 "With IMDSv2 required, requests need a token from a PUT to /latest/api/token. Without it they get 401.")
Q("H","scenario","A stateful legacy app must run on a single EC2 instance (no clustering). Management wants automatic recovery if the underlying host fails, with the same private IP, instance ID and EBS volumes. Which feature BEST meets this?",
 ["EC2 automatic instance recovery (simplified/auto recovery via CloudWatch status checks)","A spread placement group","Hibernation","A second Elastic IP"],
 "Instance recovery moves the instance to new hardware, keeping its instance ID, private IPs, Elastic IPs and EBS data.")
session(9)
Q("M","scenario","A dev/test environment is used only 9 a.m. to 6 p.m. on weekdays. What is the simplest way to cut its EC2 costs?",
 ["Stop the instances outside working hours on a schedule","Buy 3-year RIs","Use Dedicated Hosts","Use a cluster placement group"],
 "Running 45 of 168 weekly hours cuts compute cost by about 73%. Commitments would waste money on idle hours.")
Q("M","calculation","A dev server costs $0.20/hour and runs 24/7. If it runs only 10 hours per day on 22 working days per month instead of 720 hours, what is the new monthly cost?",
 ["$44","$144","$100","$22"],
 "10 × 22 = 220 hours × $0.20 = $44, versus $144 for 720 hours.")
Q("M","direct","Which TWO instance families are optimised for storage-intensive workloads with high local disk I/O? (Choose TWO.)",
 ["I (for example i4i)","D (for example d3)","T (for example t3)","C (for example c7g)","P (for example p5)"],
 "I and D (and H) families are storage optimised. T is burstable, C is compute and P is GPU.", k=2)
Q("H","calculation","A company commits to a Compute Savings Plan of $10/hour. In one quiet hour, its eligible usage priced at Savings Plan rates totals only $7, and it has no other usage. How much is billed for that hour?",
 ["$10","$7","$3","$17"],
 "The hourly commitment is billed in full whether or not it's used: you pay $10, and $3 of commitment is wasted. That's why you should commit only to your steady baseline.")
session(10)
Q("M","scenario","A team runs ECS on EC2 and wants the cluster to add EC2 instances automatically when tasks can't be placed due to lack of capacity. What should they use?",
 ["ECS capacity providers with managed scaling (Auto Scaling group)","An ECR lifecycle policy","A larger task definition","Elastic IPs"],
 "Capacity providers link ECS to an Auto Scaling group and scale it based on task demand.")
Q("M","direct","Which TWO statements about ECS clusters are TRUE? (Choose TWO.)",
 ["A cluster is a logical grouping of tasks or services and their capacity","A cluster can use both Fargate and EC2 capacity providers","A cluster stores container images","A cluster can only run one task","A cluster must run in a single AZ"],
 "Clusters group workloads and capacity. Images live in ECR, and clusters span AZs.", k=2)
Q("H","scenario","A web app runs on ECS Fargate across 2 AZs. It stores user uploads on the task's local ephemeral storage, and users report missing files after deployments. What is the BEST fix?",
 ["Store uploads in Amazon S3 or mount Amazon EFS for shared persistent storage","Increase Fargate ephemeral storage","Pin all tasks to one AZ","Disable deployments"],
 "Task storage is ephemeral and per-task. Shared persistent data belongs in S3 or EFS.")
Q("H","tricky","An exam option recommends 'Elastic Beanstalk worker environment' for a public REST API that must answer HTTP requests within 200 ms. Why is this a poor choice?",
 ["Worker environments process SQS messages in the background and don't serve public HTTP requests","Worker environments only run Java","Worker environments can't scale","Worker environments need Kubernetes"],
 "Public request/response APIs belong in the web server tier. The worker tier is for asynchronous jobs.")
Q("H","scenario","A team needs to run a nightly 30-minute containerised batch job on a schedule with no servers to manage and no always-on cost. Which is BEST?",
 ["An EventBridge Scheduler rule that runs an ECS task on Fargate","An always-on ECS service with 1 task on EC2","Elastic Beanstalk web tier","An EKS cluster with managed node groups running 24/7"],
 "Scheduled Fargate tasks run only when needed and need no server management.")
