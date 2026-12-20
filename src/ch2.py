from qlib import Q, chapter, session
chapter(2)

# ---------------- Session 3: Well-Architected and design patterns
session(3)
Q("E","direct","How many pillars does the AWS Well-Architected Framework have?",
 ["6","5","4","7"],
 "Operational excellence, Security, Reliability, Performance efficiency, Cost optimisation and Sustainability.")
Q("E","direct","Which pillar was added to the Well-Architected Framework most recently?",
 ["Sustainability","Security","Reliability","Operational excellence"],
 "Sustainability became the sixth pillar in 2021.")
Q("E","direct","Which pillar focuses on running and monitoring systems and continually improving processes, including infrastructure as code?",
 ["Operational excellence","Reliability","Performance efficiency","Cost optimisation"],
 "Operational excellence covers operations as code, small reversible changes and learning from failures.")
Q("E","direct","Which pillar focuses on a workload's ability to recover from failures and meet demand?",
 ["Reliability","Security","Sustainability","Operational excellence"],
 "Reliability covers automatic recovery, horizontal scaling and testing recovery procedures.")
Q("E","direct","Which pillar is MOST concerned with protecting data at rest and in transit?",
 ["Security","Performance efficiency","Reliability","Cost optimisation"],
 "Data protection, identity, detection and traceability are part of the Security pillar.")
Q("E","direct","Which free AWS service reviews your workloads against Well-Architected best practices?",
 ["AWS Well-Architected Tool","AWS Trusted Advisor Priority","AWS Config Conformance Packs","AWS Artifact"],
 "The Well-Architected Tool asks questions about a workload and produces a list of risks and an improvement plan.")
Q("E","direct","Which is one of the Well-Architected general design principles?",
 ["Stop guessing your capacity needs","Make large changes infrequently","Test only in development, never at production scale","Avoid automation to reduce risk"],
 "The principles: stop guessing capacity, test at production scale, automate, allow evolutionary architectures, drive with data, improve through game days.")
Q("E","direct","Using AWS Graviton instances and right-sizing to reduce energy use maps BEST to which pillar?",
 ["Sustainability","Operational excellence","Security","Reliability"],
 "Sustainability focuses on reducing the environmental impact of workloads, for example through efficient hardware and higher utilisation.")
Q("E","direct","In a classic three-tier architecture, which tier is usually the ONLY one exposed to the internet?",
 ["The web (presentation) tier","The application tier","The database tier","All tiers equally"],
 "Only the web tier (often behind a load balancer) faces the internet. App and data tiers sit in private subnets.")
Q("E","direct","Which pillar does using Spot Instances and Savings Plans MOST directly support?",
 ["Cost optimisation","Reliability","Security","Operational excellence"],
 "Choosing the right pricing model to pay only for what you need is part of Cost optimisation.")
Q("E","direct","Adding Amazon CloudFront and Amazon ElastiCache to reduce latency maps to which pillar?",
 ["Performance efficiency","Security","Cost optimisation","Sustainability"],
 "Using caching and global edge delivery to serve users faster is Performance efficiency.")
Q("E","direct","Running practice failure events ('game days') supports which design principle?",
 ["Improve through game days","Stop guessing capacity","Drive architectures using data","Automate to make experimentation easier"],
 "Game days simulate failures to test and improve operations and recovery.")
Q("M","scenario","A web application runs on one large EC2 instance and goes offline when that instance fails. Which change BEST follows the Reliability pillar?",
 ["Run multiple smaller instances in an Auto Scaling group across two AZs behind a load balancer","Move to an even larger instance","Enable termination protection","Take daily snapshots of the instance"],
 "Reliability favours horizontal scaling across failure domains with automatic recovery. A larger instance is still a single point of failure.")
Q("M","scenario","A team applies changes to production by logging in and editing servers by hand, and mistakes are common. Which practice BEST addresses this under Operational excellence?",
 ["Define infrastructure as code (for example AWS CloudFormation) and make small, reversible changes","Give more people administrator access","Make changes less often but in large batches","Disable monitoring to reduce noise"],
 "Operations as code and small, frequent, reversible changes reduce human error.")
Q("M","scenario","An order processing system loses orders when the payment tier is slow. Which pattern BEST improves resilience?",
 ["Decouple tiers with an Amazon SQS queue","Put both tiers on the same instance","Increase the timeout on the web tier","Use a single AZ to reduce network hops"],
 "A queue absorbs bursts and retries, so a slow downstream tier doesn't cause failures upstream.")
Q("M","direct","Which TWO are characteristics of a highly available web architecture on AWS? (Choose TWO.)",
 ["Load balancer distributing traffic across multiple AZs","Database configured for Multi-AZ failover","All instances in a single subnet","Static IP on one EC2 instance","One very large instance"],
 "HA removes single points of failure: instances across AZs behind a load balancer and a Multi-AZ database.", k=2)
Q("M","tricky","Scaling vertically versus horizontally: which is preferred by the Reliability pillar and why?",
 ["Horizontal, because many small resources reduce the impact of a single failure","Vertical, because a bigger instance never fails","Vertical, because it's cheaper","Neither; Reliability doesn't consider scaling"],
 "Horizontal scaling spreads load across many resources, so one failure affects only a small part of the workload.")
Q("M","scenario","A company wants a free, structured review of an important workload to find high-risk issues, and wants to track improvements over time. Which should they use?",
 ["AWS Well-Architected Tool with milestones","AWS Cost Explorer","Amazon Inspector","AWS Outposts"],
 "The Well-Architected Tool records answers, identifies high and medium risks, and lets you save milestones to track progress.")
Q("M","tricky","An exam option states: 'Running the Well-Architected Tool will automatically fix the high-risk issues it finds.' Is this correct?",
 ["No, the tool reviews and recommends but doesn't change resources","Yes, it remediates automatically","Yes, but only for security issues","Only when AWS Config is enabled"],
 "The Well-Architected Tool is a review and reporting tool. You have to implement the improvements yourself.")
Q("M","scenario","Static images on a web app are served from EC2 instances, using CPU and increasing cost. Which change BEST improves performance efficiency and cost?",
 ["Store images in Amazon S3 and serve them through Amazon CloudFront","Add more EC2 instances to serve images","Store images on instance store volumes","Serve images from the database"],
 "Offloading static content to S3 + CloudFront removes the load from instances and caches content near users.")
Q("M","direct","Which pillar's design principles include 'go global in minutes' and 'use serverless architectures'?",
 ["Performance efficiency","Operational excellence","Security","Reliability"],
 "Performance efficiency includes democratising advanced technologies, going global in minutes, using serverless, and experimenting more often.")
Q("M","direct","'Implement a strong identity foundation' and 'enable traceability' are design principles of which pillar?",
 ["Security","Operational excellence","Reliability","Cost optimisation"],
 "Both are Security pillar principles, along with protecting data in transit and at rest and preparing for security events.")
Q("M","scenario","A company uses custom 'Lenses' in a review tool to add questions specific to serverless applications. Which service is this?",
 ["AWS Well-Architected Tool","AWS Systems Manager","Amazon CloudWatch","AWS CloudFormation"],
 "The Well-Architected Tool supports lenses such as the Serverless, SaaS and Machine Learning lenses.")
Q("H","scenario","A three-tier app has web servers in public subnets that connect directly to an RDS instance, also in a public subnet. Which change BEST improves security without reducing availability?",
 ["Move app and database tiers to private subnets; allow DB access only from the app tier's security group","Make the database publicly accessible with a strong password","Move all tiers onto one instance","Put the database behind CloudFront"],
 "Multi-tier security means only the web tier is public, and lower tiers accept traffic only from the tier above, using security group references.")
Q("H","scenario","An application has a 99.99% availability target. Today it runs on 2 EC2 instances in one AZ with a single-AZ RDS database. Which TWO changes are MOST needed? (Choose TWO.)",
 ["Spread the EC2 instances across multiple AZs in an Auto Scaling group behind an ALB","Enable RDS Multi-AZ","Upgrade to larger EC2 instance types","Enable detailed monitoring","Add an Elastic IP to each instance"],
 "Both the compute and database tiers are single-AZ points of failure. Multi-AZ compute and a Multi-AZ database remove them; bigger instances or monitoring don't.", k=2)
Q("H","tricky","A question asks which pillar is MOST improved by 'using managed services such as Amazon RDS instead of self-managed databases on EC2 to reduce the time spent on undifferentiated tasks'. Which is BEST?",
 ["Operational excellence","Security","Performance efficiency","Sustainability"],
 "Reducing operational burden (patching, backups) through managed services is a core Operational excellence theme, though it touches other pillars too.")
Q("H","scenario","An e-commerce site experiences a 10× traffic surge during sales. Today, operators add servers by hand two days in advance and remove them later. Which design best satisfies BOTH reliability and cost optimisation?",
 ["Use an Auto Scaling group with target tracking behind an ALB across multiple AZs","Keep 10× capacity running all year","Buy Reserved Instances for peak capacity","Use one Dedicated Host sized for peak"],
 "Auto Scaling adds capacity when needed and removes it after, matching supply to demand (cost) while keeping the app available (reliability).")
Q("H","tricky","Which statement about the Well-Architected pillars is MOST accurate?",
 ["Pillars can involve trade-offs; for example, more redundancy improves reliability but increases cost","Each pillar must be maximised independently with no trade-offs","Security can be traded off for cost when needed","Sustainability replaces Cost optimisation"],
 "Architects balance pillars according to business needs, but security is generally not traded away.")
Q("H","scenario","A company wants to detect that a deployment has failed and roll back automatically, using metrics instead of human judgement. Which design principles does this BEST demonstrate?",
 ["Automate, drive architectures using data, and make small reversible changes","Stop guessing capacity","Go global in minutes","Use economies of scale"],
 "Metric-driven automated rollback follows 'drive with data', automation and reversible changes (Operational excellence and Reliability).")
Q("H","scenario","A data-processing tier is CPU-bound on general purpose instances and also idle 70% of the day. Which change addresses BOTH performance efficiency and cost optimisation?",
 ["Switch to compute optimised instances in an Auto Scaling group that scales on CPU","Move to memory optimised instances running 24/7","Use larger general purpose instances","Add an ElastiCache cluster"],
 "Choosing the right family (C for CPU-bound) improves performance. Scaling in when idle removes wasted capacity.")
Q("H","tricky","Which option is NOT aligned with the Well-Architected Reliability pillar?",
 ["Depending on a manual runbook executed by one specific engineer to fail over","Automatically recovering from failure","Testing recovery procedures","Managing change through automation"],
 "Reliability wants automated recovery and tested procedures, not a single person as a point of failure.")
Q("H","direct","Which TWO are general design principles of the Well-Architected Framework? (Choose TWO.)",
 ["Allow for evolutionary architectures","Test systems at production scale","Avoid using metrics to drive design","Prefer large one-time deployments","Size infrastructure for maximum expected peak at all times"],
 "Evolutionary architectures and testing at production scale are core principles. The others contradict them.", k=2)
Q("M","tricky","Which pillar would a question MOST likely be testing if it mentions 'CloudTrail logs', 'KMS keys' and 'least privilege'?",
 ["Security","Reliability","Performance efficiency","Sustainability"],
 "Traceability, encryption and least privilege are all Security pillar concepts.")
Q("H","calculation","Two instances each have 99% availability, and the application works if at least one is running. Assuming independent failures, what is the theoretical availability of the pair?",
 ["99.99%","99%","98.01%","99.9%"],
 "The app fails only when both fail: 0.01 × 0.01 = 0.0001. Availability = 1 − 0.0001 = 99.99%.")
Q("H","calculation","A web tier (99.9% available) and a database tier (99.9% available) are both needed for the app to work. Ignoring other components, what is the combined availability?",
 ["About 99.8%","99.9%","99.99%","99.0%"],
 "Components in series multiply: 0.999 × 0.999 ≈ 0.998, or 99.8%. Every required component lowers overall availability.")

# ---------------- Session 4: shared responsibility
session(4)
Q("E","direct","Under the shared responsibility model, who is responsible for the physical security of AWS data centres?",
 ["AWS","The customer","Shared equally","An external auditor"],
 "AWS is responsible for security OF the cloud, including facilities and hardware.")
Q("E","direct","Who is responsible for patching the guest operating system on an Amazon EC2 instance?",
 ["The customer","AWS","AWS for Linux, the customer for Windows","Nobody; EC2 patches itself"],
 "EC2 is IaaS. The customer manages the guest OS, including patches.")
Q("E","direct","Who is responsible for patching the operating system that runs an Amazon RDS database?",
 ["AWS","The customer","The database vendor","The customer, during the maintenance window"],
 "RDS is managed: AWS patches the underlying OS and the database engine (in the maintenance window you choose).")
Q("E","direct","Who is responsible for configuring security group rules on EC2 instances?",
 ["The customer","AWS","AWS Support","It is automatic"],
 "Network configuration such as security groups is part of security IN the cloud, which is the customer's job.")
Q("E","direct","Who decides whether data stored in Amazon S3 is encrypted and how?",
 ["The customer","AWS alone","The S3 service team","The customer's ISP"],
 "Data protection choices are the customer's. S3 encrypts new objects with SSE-S3 by default, but the customer chooses the configuration.")
Q("E","direct","What should you do FIRST after creating a new AWS account?",
 ["Enable MFA on the root user","Create access keys for the root user","Delete the default VPC","Purchase Reserved Instances"],
 "Securing the root user with MFA is the first step. Root access keys should never be created.")
Q("E","direct","Which TWO tasks are AWS's responsibility? (Choose TWO.)",
 ["Maintaining the hypervisor (virtualisation layer)","Replacing failed physical disks","Writing IAM policies for your users","Encrypting customer application data","Configuring your security groups"],
 "AWS owns the infrastructure layers: hardware, facilities, network and virtualisation. IAM, encryption choices and SGs belong to the customer.", k=2)
Q("E","direct","'Security OF the cloud' refers to:",
 ["AWS protecting the infrastructure that runs all AWS services","The customer protecting their data","The customer's firewall configuration","IAM user passwords"],
 "AWS is responsible for security of the cloud; the customer is responsible for security in the cloud.")
Q("E","direct","Which service can alert you when your estimated AWS charges exceed a set amount?",
 ["AWS Budgets","AWS Artifact","Amazon Inspector","AWS Shield"],
 "AWS Budgets sends alerts when actual or forecast costs or usage pass a threshold. CloudWatch billing alarms are an alternative.")
Q("E","direct","Which statement about root user access keys is a best practice?",
 ["Do not create them; delete any that exist","Create them for daily automation","Share them with administrators","Rotate them every year and keep using them"],
 "Root access keys give unrestricted access, so AWS recommends never creating them.")
Q("M","scenario","A company runs MySQL on EC2. Who is responsible for installing MySQL security patches?",
 ["The customer","AWS","AWS, because it is a database","Oracle"],
 "On EC2 the customer manages everything above the hypervisor, including the database software.")
Q("M","scenario","A company moves its MySQL database from EC2 to Amazon RDS for MySQL. Which responsibility moves from the customer to AWS?",
 ["Patching the database engine and the underlying OS","Managing database user accounts","Configuring security group rules","Deciding whether to encrypt data"],
 "With RDS, AWS handles OS and engine patching. User accounts, network rules and encryption choices stay with the customer.")
Q("M","tricky","An S3 bucket containing customer records was found publicly readable. Under the shared responsibility model, who was responsible for preventing this?",
 ["The customer","AWS","Shared equally","The customer's internet provider"],
 "Bucket policies, ACLs and Block Public Access settings are customer configuration: security IN the cloud.")
Q("M","scenario","A company wants an email alert when its monthly spending is forecast to exceed $1,000. What is the simplest solution?",
 ["Create an AWS Budget with a forecasted-cost alert","Write a Lambda function to poll the billing API hourly","Enable CloudTrail","Use AWS Trusted Advisor"],
 "AWS Budgets supports forecast-based alerts out of the box.")
Q("M","tricky","An engineer tries to create a CloudWatch billing alarm in ap-south-1 but can't find billing metrics. What is the MOST likely cause?",
 ["Billing metrics are only available in us-east-1, after enabling billing alerts","Billing alarms are only available to root users","CloudWatch doesn't support billing","The account has no IAM users"],
 "Estimated charges metrics are published in us-east-1 (N. Virginia), and 'Receive Billing Alerts' must be turned on first.")
Q("M","direct","For AWS Lambda, which is the customer's responsibility?",
 ["The function code and its IAM permissions","Patching the runtime host OS","Scaling the underlying servers","Physical security of the data centre"],
 "With serverless, AWS manages the infrastructure and runtime environment. You own the code, configuration and permissions.")
Q("M","direct","Which TWO steps are recommended when securing a new AWS account? (Choose TWO.)",
 ["Use IAM Identity Center or an admin IAM user for daily tasks instead of root","Turn on AWS CloudTrail","Create root access keys for scripts","Disable MFA to simplify sign-in","Share the root password with the team"],
 "Lock away the root user, use separate admin identities and record API activity with CloudTrail.", k=2)
Q("M","scenario","A security team wants to be notified automatically about threats such as unusual API calls and crypto-mining from compromised instances. Which service should be enabled?",
 ["Amazon GuardDuty","AWS Budgets","AWS Artifact","Amazon Macie only"],
 "GuardDuty is a threat detection service that analyses CloudTrail, VPC Flow Logs and DNS logs.")
Q("M","tricky","Which responsibility is SHARED between AWS and the customer in some form, depending on the service?",
 ["Patch management (AWS patches the infrastructure; customers patch their guest OS and apps)","Physical data-centre security","Hypervisor maintenance","Customer data classification"],
 "Patch management, configuration management and awareness and training are shared controls. Physical security is AWS-only; data classification is customer-only.")
Q("M","scenario","An auditor needs AWS's own compliance reports (for example SOC and ISO certifications) to prove AWS secures its infrastructure. Where can these be downloaded?",
 ["AWS Artifact","AWS Config","Amazon Inspector","AWS Trusted Advisor"],
 "AWS Artifact provides on-demand access to AWS compliance reports and agreements.")
Q("H","tricky","A company uses Amazon RDS. An attacker reaches the database because the security group allows port 3306 from 0.0.0.0/0 and the master password is weak. Which statement is correct?",
 ["Both failures are the customer's responsibility","AWS is responsible because RDS is a managed service","AWS is responsible for the password; the customer for the security group","AWS is responsible for the security group; the customer for the password"],
 "Even on managed services, network access rules and database credentials are customer configuration.")
Q("H","scenario","A company runs containers on AWS Fargate. Which TWO are the customer's responsibility? (Choose TWO.)",
 ["Vulnerabilities in the container image and application code","IAM task role permissions","Patching the Fargate host OS","Replacing failed Fargate host hardware","Hypervisor security"],
 "Fargate removes host management, but the image contents, code and permissions stay with the customer.", k=2)
Q("H","scenario","A team asks: 'Since AWS handles security of S3, do we still need to configure encryption and bucket policies?' What is the BEST answer?",
 ["Yes, access control and encryption settings are the customer's responsibility even on managed services","No, AWS fully secures customer data on S3","Only if the bucket is in us-east-1","Only for objects over 5 GB"],
 "AWS secures the S3 infrastructure. Who can access the data and how it's protected are always customer decisions.")
Q("H","tricky","Which statement is FALSE about the shared responsibility model?",
 ["The customer's responsibilities are the same for EC2, RDS and Lambda","The customer always controls who can access their data","AWS is always responsible for physical security","More managed services shift more responsibility to AWS"],
 "Responsibilities vary by service type. For example, the customer patches the OS on EC2 but not on RDS or Lambda.")
Q("H","scenario","A new account has only the root user. A developer needs to deploy resources daily, and finance needs to see bills. Which setup is MOST secure?",
 ["Enable root MFA, store root credentials safely, and create least-privilege identities for the developer and finance","Share the root login with both, with MFA","Create root access keys for the developer and console access for finance","Use one shared IAM admin user for both teams"],
 "Root is for emergency tasks only. Each person gets their own identity with only the permissions their job needs.")
Q("H","direct","Which TWO controls are considered 'inherited' by customers from AWS? (Choose TWO.)",
 ["Physical and environmental controls of data centres","Hardware lifecycle management of AWS infrastructure","IAM user permission design","Guest OS patching on EC2","Application-level input validation"],
 "Customers inherit AWS's infrastructure controls. Identity, guest OS and application security are customer-owned.", k=2)
Q("H","scenario","An EC2 instance was compromised through an unpatched vulnerability in a web framework installed by the customer. Who was responsible for patching it?",
 ["The customer","AWS","AWS, because EC2 is an AWS service","The framework vendor alone"],
 "Software that customers install on EC2 (OS, middleware, frameworks, apps) is the customer's responsibility.")
Q("H","tricky","A question asks for the MOST secure way to manage an AWS account's root user. Which option is BEST?",
 ["Enable hardware or virtual MFA, delete root access keys, and use root only for tasks that require it","Use root daily but with a long password","Rotate root access keys monthly","Disable the root user completely through an IAM policy"],
 "IAM policies can't restrict or disable the root user in a standalone account. Secure it with MFA, no access keys, and rare use.")
Q("H","calculation","An EC2-based database costs $400/month in instances and takes an engineer 10 hours/month to patch and back up at $50/hour. The equivalent RDS instance costs $650/month and needs 1 hour/month of engineer time. Which is cheaper in total each month, and by how much?",
 ["RDS, by $200","EC2, by $250","EC2, by $50","They cost the same"],
 "EC2: $400 + 10 × $50 = $900. RDS: $650 + 1 × $50 = $700. RDS is cheaper by $200 once operational effort is counted.")
Q("H","scenario","A company must prove to auditors that no one can use the root user without a physical token. Which control BEST meets this?",
 ["Assign a hardware MFA device (security key or TOTP token) to the root user","Use a virtual MFA app on a shared phone","Set a 64-character password","Create an SCP that denies all root actions in the standalone account"],
 "A hardware MFA device requires physical possession. SCPs only apply in AWS Organizations member accounts, not a standalone account's root.")
Q("H","scenario","A company runs workloads on EC2, RDS and S3. Which single responsibility is the customer's for ALL THREE services?",
 ["Managing IAM permissions that control who can access the resources","Patching the operating system","Maintaining the hardware","Patching the database engine"],
 "IAM and access control are always the customer's, whatever the service type.")
Q("H","tricky","An exam answer suggests 'Ask AWS Support to configure least-privilege IAM policies for your users to meet the shared responsibility model'. Why is this wrong?",
 ["IAM configuration is the customer's responsibility","AWS Support can only configure EC2","IAM policies can't express least privilege","Least privilege is AWS's responsibility under the model"],
 "Identity and access management is always part of security IN the cloud, owned by the customer.")
Q("M","calculation","A company enables an AWS Budget of $3,000/month with an alert at 80% of actual spend. At what spend will the first alert trigger?",
 ["$2,400","$3,000","$2,000","$3,600"],
 "80% × $3,000 = $2,400.")
Q("E","direct","Which statement BEST describes 'security IN the cloud'?",
 ["The customer's responsibility for what they build and store on AWS","AWS's responsibility for data-centre guards","AWS's responsibility for the global network","The hypervisor's isolation of instances"],
 "Security IN the cloud covers customer data, identities, configuration, guest OS and applications.")
Q("E","calculation","An AWS Budget is set to $500 per month with alerts at 50%, 80% and 100% of actual spend. How many alerts will have been sent by the time spend reaches $420?",
 ["2","1","3","0"],
 "The thresholds are $250, $400 and $500. Spend of $420 has passed $250 and $400, so 2 alerts.")
