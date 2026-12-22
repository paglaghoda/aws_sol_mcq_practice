from qlib import Q, chapter, session
chapter("4")

# ---------- Session 6: compute overview, launching EC2
session(6)
Q("E","direct","Which AWS service provides resizable virtual servers in the cloud?",
 ["Amazon EC2","Amazon S3","AWS Lambda","Amazon RDS"],
 "Amazon Elastic Compute Cloud (EC2) provides virtual servers (instances).")
Q("E","direct","What is an Amazon Machine Image (AMI)?",
 ["A template that contains the operating system and software used to launch an EC2 instance","A backup of an S3 bucket","A firewall for EC2 instances","A type of EBS volume"],
 "An AMI includes the OS, software, launch permissions and block device mapping.")
Q("E","direct","Which feature acts as a virtual firewall that controls inbound and outbound traffic for an EC2 instance?",
 ["Security group","Key pair","AMI","Instance profile"],
 "Security groups are stateful virtual firewalls at the instance level.")
Q("E","direct","Which AWS service provides simple virtual private servers with a predictable monthly price, aimed at small projects?",
 ["Amazon Lightsail","Amazon EC2 Dedicated Hosts","AWS Batch","Amazon EKS"],
 "Lightsail bundles compute, storage and networking for a fixed monthly price.")
Q("M","scenario","A developer wants an EC2 instance to install and start a web server automatically the first time it boots. Where should the script be placed?",
 ["User data","Instance metadata tags","The security group","The key pair"],
 "User data scripts run as root when the instance first launches.")
Q("M","scenario","A web server on EC2 is running, but users cannot reach its website. The web service is installed and started. What should be checked FIRST?",
 ["Whether the security group allows inbound HTTP (port 80) or HTTPS (port 443)","Whether the AMI is encrypted","Whether the instance has a key pair","Whether the instance is in a placement group"],
 "Security groups block all inbound traffic by default, so web ports must be allowed.")
Q("M","direct","Which statement about security groups is TRUE?",
 ["They are stateful and support allow rules only","They are stateless and support deny rules","They are applied at the subnet level","By default they allow all inbound traffic"],
 "Return traffic is automatically allowed (stateful), and only allow rules can be added. By default all inbound is blocked.")
Q("M","direct","Which methods can be used to connect to a Linux EC2 instance? (Select TWO.)",
 ["EC2 Instance Connect","An SSH client using the instance's key pair","Amazon CloudFront","AWS Artifact","Amazon S3 Transfer Acceleration"],
 "Linux instances are reached with SSH (or PuTTY on Windows), EC2 Instance Connect or Session Manager.", k=2)
Q("MH","tricky","An EC2 instance is stopped. Which charges continue to apply?",
 ["Charges for attached EBS volumes","Charges for instance compute hours","No charges of any kind","Charges for the AMI only"],
 "A stopped instance isn't billed for compute, but its EBS storage (and any Elastic IP) is still billed.")
Q("MH","tricky","A company needs to block traffic from one specific malicious IP address. A team member suggests adding a deny rule to the security group. Why won't this work?",
 ["Security groups support only allow rules; use a network ACL deny rule instead","Security groups can only reference IPv6 addresses","Deny rules must be written in user data","Security groups do not filter inbound traffic"],
 "Security groups can't deny. Network ACLs (subnet level, stateless) support explicit deny rules.")
Q("MH","scenario","An instance is rebooted. What happens to its public IPv4 address?",
 ["It stays the same","It changes to a new address","It becomes an Elastic IP address","It is removed permanently"],
 "A reboot keeps the instance on the same host with the same IPs. A stop and start can change the public IP.")
Q("MH","direct","Which AWS compute services run code or containers WITHOUT the customer managing servers? (Select TWO.)",
 ["AWS Lambda","AWS Fargate","Amazon EC2","Amazon Lightsail","EC2 Dedicated Hosts"],
 "Lambda and Fargate are serverless. EC2, Lightsail and Dedicated Hosts all give you servers to manage.", k=2)
Q("H","scenario","In the Introduction to Amazon EC2 lab, a student tries to change a running instance's type from t3.micro to t3.small, but the option is unavailable. What must the student do first?",
 ["Stop the instance","Terminate the instance","Reboot the instance","Detach the security group"],
 "The instance type of an EBS-backed instance can only be changed while it's stopped.")
Q("H","scenario","An instance has termination protection enabled. An administrator tries to terminate it from the console. What happens?",
 ["The termination is refused until termination protection is disabled","The instance is terminated immediately","The instance is stopped instead","AWS Support must approve the termination"],
 "Termination protection prevents accidental termination through the console, CLI or API until it's turned off.")
Q("H","tricky","A user loses the private key file for a key pair used by a running Linux instance. Which statement is correct?",
 ["AWS doesn't store the private key, so it can't be recovered from AWS; use another access method such as Session Manager or EC2 Instance Connect","AWS Support can email the private key","The private key can be downloaded again from the EC2 console","The instance must be deleted immediately"],
 "AWS keeps only the public key. The private key is downloaded once, so other access methods are needed.")

# ---------- Session 7: instance families, purchase options, cost optimisation
session(7)
Q("E","direct","Which EC2 purchasing option offers the largest discount but can be interrupted by AWS with a two-minute warning?",
 ["Spot Instances","On-Demand Instances","Reserved Instances","Dedicated Hosts"],
 "Spot Instances use spare capacity at up to 90% off, but AWS can reclaim them.")
Q("E","direct","Which EC2 instance family is optimised for compute-intensive workloads such as batch processing and media transcoding?",
 ["Compute optimised (C)","Memory optimised (R)","Storage optimised (I)","General purpose (T)"],
 "C instances have a high ratio of CPU to memory.")
Q("E","direct","Which purchasing option requires no upfront commitment and is billed only for the compute time used?",
 ["On-Demand Instances","Reserved Instances","Savings Plans","Dedicated Hosts with a 3-year term"],
 "On-Demand is pay-as-you-go with no long-term commitment.")
Q("E","direct","Which EC2 instance family is BEST for machine learning model training that needs GPUs?",
 ["Accelerated computing (P)","Memory optimised (R)","Compute optimised (C)","General purpose (M)"],
 "Accelerated computing instances such as P use GPUs for ML training.")
Q("M","scenario","A company runs a web application at a steady load 24 hours a day and plans to keep it for 3 years. Which purchasing option provides the MOST savings compared with On-Demand?",
 ["Reserved Instances or a Savings Plan with a 3-year term","Spot Instances","On-Demand Instances","Dedicated Instances paid hourly"],
 "Steady, predictable long-term usage is the case for commitments, which save up to 72%. Spot isn't suitable for an always-on web app.")
Q("M","scenario","A company must use existing server-bound software licences that are tied to physical CPU sockets. Which EC2 option is required?",
 ["Dedicated Hosts","Spot Instances","Savings Plans on shared tenancy","On-Demand Instances"],
 "Dedicated Hosts give visibility of physical sockets and cores for bring-your-own-licence (BYOL).")
Q("M","scenario","A company wants a recommendation on whether its EC2 instances are over-sized based on actual utilisation. Which AWS service should it use?",
 ["AWS Compute Optimizer","AWS Artifact","Amazon Inspector","AWS Shield"],
 "Compute Optimizer analyses usage metrics and recommends right-sized instance types.")
Q("MH","scenario","A company commits to a consistent amount of compute spend per hour for 1 year, but wants the flexibility to change instance families, Regions, and also cover AWS Lambda and Fargate. Which option fits?",
 ["Compute Savings Plans","Standard Reserved Instances","Spot Instances","Dedicated Hosts"],
 "Compute Savings Plans commit to $/hour and apply across EC2 families and Regions, Fargate and Lambda.")
Q("MH","scenario","An in-memory database needs a large amount of RAM relative to CPU. Which instance family is MOST appropriate?",
 ["Memory optimised (R or X)","Compute optimised (C)","Storage optimised (D)","Burstable general purpose (T)"],
 "Memory optimised families have a high memory-to-CPU ratio for in-memory workloads.")
Q("MH","tricky","Which statement about T-family (for example t3.micro) instances is TRUE?",
 ["They are burstable general purpose instances that can exceed a baseline CPU level using credits","They are compute optimised for constant high CPU use","They are storage optimised with large local disks","They always include a GPU"],
 "T instances are general purpose and burst above a baseline using CPU credits. They suit low average, spiky CPU loads.")
Q("MH","direct","Which of the following are pillars of EC2 cost optimisation? (Select TWO.)",
 ["Right-size instances to the workload","Turn off resources when they are not needed (increase elasticity)","Always choose the largest instance type","Run every workload on Dedicated Hosts","Disable monitoring to save cost"],
 "The four pillars are right-sizing, increasing elasticity, choosing the optimal pricing model and optimising storage.", k=2)
Q("H","calculation","An instance costs $0.10 per hour On-Demand. A Reserved Instance for the same instance gives a 60% discount. If the instance runs 24/7 for a 30-day month (720 hours), how much does the company save that month with the RI?",
 ["$43.20","$72.00","$28.80","$60.00"],
 "On-Demand cost = 720 × $0.10 = $72. A 60% saving = $72 × 0.60 = $43.20 (the RI costs $28.80).")
Q("H","calculation","A Spot price is 80% below the On-Demand price of $0.50 per hour. What does it cost to run 100 hours of this instance on Spot?",
 ["$10","$40","$50","$80"],
 "The Spot price is $0.50 × 0.20 = $0.10 per hour. 100 hours × $0.10 = $10.")
Q("H","tricky","A company needs its instances to run on hardware not shared with other AWS customers, but has no licensing need to see sockets or cores. Which option is the MOST cost-effective fit?",
 ["Dedicated Instances","Dedicated Hosts","Spot Instances","Capacity Reservations on shared hardware"],
 "Dedicated Instances isolate hardware per customer without host-level visibility. Dedicated Hosts are for BYOL and cost more. Spot and Capacity Reservations use shared hardware.")
Q("H","scenario","A data analytics job runs nightly, can be stopped and restarted at any time, and the company wants the lowest possible cost. Which purchasing option should it choose?",
 ["Spot Instances","3-year Reserved Instances","On-Demand Capacity Reservations","Dedicated Hosts"],
 "Interruptible, flexible work at the lowest cost is the Spot use case. Reservations and RIs suit steady, must-run capacity.")

# ---------- Session 8: Elastic Beanstalk and Lambda
session(8)
Q("E","direct","Which AWS service runs code in response to events without provisioning or managing servers?",
 ["AWS Lambda","Amazon EC2","Amazon Lightsail","AWS Outposts"],
 "Lambda is serverless compute triggered by events such as S3 uploads or API calls.")
Q("E","direct","What is the maximum execution time for a single AWS Lambda function invocation?",
 ["15 minutes","5 minutes","1 hour","24 hours"],
 "A Lambda invocation can run for up to 15 minutes.")
Q("E","direct","What does AWS charge for AWS Elastic Beanstalk itself?",
 ["Nothing; you pay only for the AWS resources it creates","A fixed monthly fee per application","A per-deployment fee","A percentage of the EC2 cost"],
 "Beanstalk has no additional charge. You pay for EC2, load balancers and other resources it provisions.")
Q("M","scenario","A developer wants to deploy a Java web application without designing the infrastructure, but still wants access to the EC2 instances created. Which service fits BEST?",
 ["AWS Elastic Beanstalk","AWS Lambda","Amazon S3 static website hosting","Amazon WorkMail"],
 "Beanstalk creates EC2, a load balancer and Auto Scaling for you, and you keep full access to them.")
Q("M","direct","In AWS Elastic Beanstalk, which environment tier processes background jobs from an Amazon SQS queue?",
 ["Worker tier","Web server tier","Database tier","Edge tier"],
 "Worker environments pull messages from SQS for background processing.")
Q("M","direct","How is AWS Lambda priced?",
 ["By number of requests and the duration of execution (with memory allocated)","By the number of servers provisioned","By a fixed hourly rate per function","By the size of the function's code only"],
 "Lambda charges per request and per millisecond of duration, which scales with the memory configured.")
Q("M","direct","Which of the following are characteristics of serverless computing? (Select TWO.)",
 ["No servers to provision or manage","Automatic scaling with usage","Customers patch the underlying operating system","Fixed capacity that must be pre-purchased","Billing for idle servers"],
 "Serverless removes server management, scales automatically and bills only when code runs.", k=2)
Q("MH","scenario","A company wants a thumbnail generated automatically each time an image is uploaded to an Amazon S3 bucket, with no servers to manage. Which solution is BEST?",
 ["An S3 event notification that triggers an AWS Lambda function","An EC2 instance that checks the bucket every minute","An Elastic Beanstalk web server tier","A Dedicated Host running a cron job"],
 "S3 events invoking Lambda is the classic event-driven serverless pattern.")
Q("MH","tricky","A video processing job takes 2 hours to complete. Why is AWS Lambda NOT a suitable choice for a single run of this job?",
 ["A single Lambda invocation can run for at most 15 minutes","Lambda can't process video","Lambda requires Dedicated Hosts","Lambda only runs in one Region"],
 "The 15-minute limit rules out long-running jobs. Use EC2, Fargate or AWS Batch instead.")
Q("MH","direct","Which components make up an AWS Elastic Beanstalk deployment? (Select TWO.)",
 ["Application","Environment","Placement group","Backup vault","Hosted zone"],
 "An application contains application versions, which are deployed to environments (for example dev and prod).", k=2)
Q("MH","scenario","An Elastic Beanstalk environment must serve a public website through a load balancer and scale across multiple instances. Which environment type should be chosen?",
 ["Load balanced (web server tier)","Single instance (worker tier)","Single instance (web server tier)","Worker tier with no load balancer"],
 "A load-balanced web server environment adds an ELB and Auto Scaling across instances.")
Q("H","tricky","A team deploys an application to Elastic Beanstalk and later finds EC2 instances, a load balancer and an Auto Scaling group in their account. Which statement is correct?",
 ["Beanstalk created these resources in the account, and the team can view and manage them","These resources belong to AWS and cannot be accessed","The resources are free because Beanstalk is free","Beanstalk runs applications without any servers"],
 "Beanstalk provisions normal AWS resources in your account. You keep control of them and pay for them.")
Q("H","scenario","A company runs a small API that receives a few thousand requests per day at random times and is idle most of the time. It wants the LOWEST cost with no server management. Which option is BEST?",
 ["AWS Lambda behind Amazon API Gateway","Two On-Demand EC2 instances running 24/7","An Elastic Beanstalk load-balanced environment","A 3-year Reserved Instance"],
 "Lambda bills only per request and duration, so an idle API costs almost nothing. The other options pay for always-on servers.")
Q("H","direct","Which TWO statements about AWS Lambda are TRUE? (Select TWO.)",
 ["Memory can be configured from 128 MB up to 10 GB","Functions can be triggered by events from services such as Amazon S3","Customers must patch the Lambda host operating system","Functions run continuously like a web server","Lambda requires an Elastic Beanstalk environment"],
 "Lambda memory ranges from 128 MB to 10,240 MB and functions are event-driven. AWS manages the hosts.", k=2)
Q("H","scenario","A company wants to compare Elastic Beanstalk and Lambda for a classic, always-on web application that customers use all day. Which statement is MOST accurate?",
 ["Elastic Beanstalk fits better, because it runs continuously on servers it manages for you","Lambda always fits better, because serverless is cheaper in every case","Neither can host web applications","Both require the customer to patch operating systems"],
 "For a constant, always-on web app, Beanstalk's continuously running environment is the classic fit. Lambda is ideal for event-driven or spiky workloads.")
