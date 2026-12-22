from qlib import Q, chapter, session
chapter("1")

# ---------- Session 1: cloud computing, characteristics, advantages
session(1)
Q("E","direct","What is cloud computing?",
 ["The on-demand delivery of IT resources over the internet with pay-as-you-go pricing","Buying servers and hosting them in your own data centre","Renting a fixed number of servers on a 5-year contract","Installing software on employees' laptops"],
 "AWS defines cloud computing as on-demand delivery of compute, storage, databases and other IT resources over the internet, paid for as you go.")
Q("E","direct","Which of the following is one of the six advantages of cloud computing described by AWS?",
 ["Go global in minutes","Lock in long-term hardware contracts","Run your own data centres","Pay for peak capacity at all times"],
 "The six advantages: trade fixed for variable expense, economies of scale, stop guessing capacity, speed and agility, stop spending on data centres, go global in minutes.")
Q("E","direct","Which essential characteristic of cloud computing allows a user to provision servers without contacting the provider's staff?",
 ["On-demand self-service","Resource pooling","Measured service","Broad network access"],
 "On-demand self-service means consumers provision resources themselves through a portal or API, with no human interaction.")
Q("E","direct","Which cloud characteristic means that usage is monitored and the customer pays only for what is consumed?",
 ["Measured service","Rapid elasticity","Resource pooling","On-demand self-service"],
 "Measured service: resource usage is metered, controlled and reported, enabling pay-per-use billing.")
Q("E","direct","How many questions are on the AWS Certified Cloud Practitioner (CLF-C02) exam, including unscored questions?",
 ["65","50","75","100"],
 "CLF-C02 has 65 questions (50 scored and 15 unscored) in 90 minutes.")
Q("M","scenario","A start-up does not want to spend money on servers before it knows whether its product will succeed. Which benefit of the AWS Cloud addresses this concern?",
 ["Trade fixed expense for variable expense","Benefit from massive economies of scale","Go global in minutes","Increase speed and agility"],
 "Paying only for what you use instead of large upfront hardware purchases is trading capital (fixed) expense for variable expense.")
Q("M","scenario","A retail website needs 10 servers most of the year but 60 servers during a two-week sale. Which cloud characteristic lets the company match capacity to this demand?",
 ["Rapid elasticity","Broad network access","Resource pooling","On-demand self-service"],
 "Rapid elasticity means resources can scale out and in quickly, often automatically, to match demand.")
Q("M","direct","Which statement BEST describes the 'benefit from massive economies of scale' advantage?",
 ["Because AWS aggregates usage from many customers, it can offer lower pay-as-you-go prices","Customers can deploy to many Regions quickly","Customers no longer need to forecast capacity","Customers can experiment quickly and cheaply"],
 "AWS's huge combined usage lowers its costs, which is passed on as lower prices. The other options are different advantages.")
Q("M","direct","Which of the following are essential characteristics of cloud computing as defined by NIST? (Select TWO.)",
 ["Resource pooling","Broad network access","Fixed monthly pricing","Dedicated hardware for each customer","Manual provisioning by the provider"],
 "The five NIST characteristics are on-demand self-service, broad network access, resource pooling, rapid elasticity and measured service.", k=2)
Q("MH","tricky","A company says: 'Moving to AWS lets us experiment with new ideas in days instead of months, and shut them down cheaply if they fail.' Which advantage does this describe?",
 ["Increase speed and agility","Stop guessing capacity","Benefit from massive economies of scale","Trade fixed expense for variable expense"],
 "Faster experimentation and delivery is 'increase speed and agility'. 'Stop guessing capacity' is about sizing, not speed.")
Q("MH","tricky","Which of the following is NOT one of the six advantages of cloud computing listed by AWS?",
 ["Guaranteed 100% uptime for all workloads","Stop spending money running and maintaining data centres","Go global in minutes","Stop guessing capacity"],
 "AWS doesn't promise 100% uptime. The other three are on the official list of six advantages.")
Q("MH","scenario","Many customers' workloads run on the same physical AWS hardware, and resources are assigned dynamically to whoever needs them. Which characteristic is this?",
 ["Resource pooling","Measured service","Rapid elasticity","Broad network access"],
 "Resource pooling (multi-tenancy) serves many customers from shared physical resources assigned on demand.")
Q("H","tricky","A manager says that moving to the cloud will 'turn our operating expenses into capital expenses'. Why is this statement incorrect?",
 ["The cloud does the opposite: it replaces upfront capital expense (CapEx) with variable operating expense (OpEx)","The cloud has no expenses at all","The cloud only affects network costs","The cloud requires buying servers upfront"],
 "The cloud trades fixed CapEx for variable OpEx, not the other way round. This reversal is a common exam trap.")
Q("H","scenario","A company previously bought servers sized for its yearly peak, leaving 70% of capacity idle most of the year. After moving to AWS it scales with real demand. Which TWO advantages has it gained MOST directly? (Select TWO.)",
 ["Stop guessing capacity","Trade fixed expense for variable expense","Go global in minutes","Benefit from a dedicated AWS account manager","Eliminate all security responsibilities"],
 "Scaling to real demand removes the need to forecast peaks, and paying per use replaces upfront purchases. Security responsibilities remain shared.", k=2)
Q("H","direct","Which statement about the CLF-C02 exam is TRUE?",
 ["There is no penalty for wrong answers, so every question should be answered","The pass mark is 720 out of 1000","The exam has 90 questions in 65 minutes","Unscored questions are marked so you can skip them"],
 "CLF-C02 scores 100–1000 with a pass mark of 700, has 65 questions in 90 minutes, and unscored items are not identified.")

# ---------- Session 2: what AWS is, access methods, CloudShell, shared responsibility
session(2)
Q("E","direct","Which AWS tool provides a web-based graphical interface for managing AWS services?",
 ["AWS Management Console","AWS CLI","AWS SDK","AWS CloudFormation"],
 "The Management Console is the browser-based UI. The CLI and SDKs are programmatic.")
Q("E","direct","A developer wants to call AWS services directly from a Python application. What should the developer use?",
 ["An AWS SDK (for example, boto3)","The AWS Management Console","AWS CloudShell only","AWS Artifact"],
 "SDKs provide language-specific libraries that call AWS APIs from application code.")
Q("E","direct","Under the AWS shared responsibility model, which of the following is a responsibility of AWS?",
 ["Physical security of data centres","Configuring security groups","Managing IAM user permissions","Encrypting customer data"],
 "AWS is responsible for security OF the cloud, including the facilities. The other items are customer responsibilities.")
Q("E","direct","Which service provides a browser-based shell that is already authenticated with the user's console credentials and has the AWS CLI preinstalled?",
 ["AWS CloudShell","Amazon EC2 Instance Connect","AWS Systems Manager","AWS Cloud9"],
 "CloudShell is a pre-authenticated browser terminal with the AWS CLI, at no extra charge.")
Q("M","scenario","A company runs its own web application on Amazon EC2. Under the shared responsibility model, which task is the company's responsibility?",
 ["Applying security patches to the guest operating system","Replacing failed physical disks","Maintaining the hypervisor","Securing the AWS global network"],
 "For IaaS (EC2), the customer manages the guest OS and above. Hardware, hypervisor and network are AWS's.")
Q("M","scenario","A company uses Amazon RDS for its database. Which task does AWS perform for the company under the shared responsibility model?",
 ["Patching the database engine and underlying operating system","Creating database user accounts","Deciding which networks can reach the database","Classifying the data stored in the database"],
 "RDS is managed: AWS patches the OS and engine. Users, network access rules and data remain customer responsibilities.")
Q("M","direct","Which of the following AWS services are global rather than Regional? (Select TWO.)",
 ["AWS Identity and Access Management (IAM)","Amazon Route 53","Amazon EC2","Amazon EBS","Amazon RDS"],
 "IAM and Route 53 (and CloudFront) are global services. EC2, EBS and RDS run in a Region.", k=2)
Q("M","scenario","A system administrator wants to run the same set of AWS commands every night from a scheduled script. Which access method is MOST appropriate?",
 ["AWS CLI","AWS Management Console","AWS Marketplace","AWS Support Center"],
 "The CLI is designed for scripting and automation from a terminal.")
Q("MH","tricky","Which responsibility is shared between AWS and the customer?",
 ["Patch management","Physical security of facilities","Customer data classification","Hypervisor maintenance"],
 "Patch management is a shared control: AWS patches infrastructure, customers patch their guest OS and applications. Physical security and hypervisors are AWS-only; data classification is customer-only.")
Q("MH","scenario","An S3 bucket containing customer records was found to be publicly readable. Who was responsible for preventing this under the shared responsibility model?",
 ["The customer, because bucket permissions are customer configuration","AWS, because S3 is a managed service","AWS and the customer equally","The internet service provider"],
 "Access configuration is always the customer's responsibility (security IN the cloud), even on managed services.")
Q("MH","direct","Which statement about AWS CloudShell is TRUE?",
 ["It provides a pre-authenticated command line in the browser with persistent storage per Region at no additional charge","It is a paid EC2 instance that runs in your VPC","It can only be used from the AWS mobile app","It is used to host production web applications"],
 "CloudShell gives a free, pre-authenticated shell with 1 GB of persistent storage per Region. It is not for hosting apps.")
Q("H","tricky","As a company moves from Amazon EC2 to AWS Lambda for an application, how does its share of security responsibility change?",
 ["It decreases, because AWS now manages the operating system and runtime environment","It increases, because serverless is less secure","It stays exactly the same","AWS takes over responsibility for the company's code and data"],
 "The more managed the service, the more AWS handles. With Lambda, AWS manages the OS and runtime, but the customer still owns code, data and permissions.")
Q("H","scenario","A company uses Amazon EC2, Amazon RDS and Amazon S3. Which responsibility belongs to the company for ALL three services?",
 ["Controlling who has access to the resources and data","Patching the operating system","Patching the database engine","Maintaining physical hardware"],
 "Identity, access and data protection are always the customer's. OS patching differs by service type.")
Q("H","direct","Which TWO tasks are the customer's responsibility under the shared responsibility model? (Select TWO.)",
 ["Configuring network firewall rules such as security groups","Enabling encryption for data stored in AWS","Decommissioning old storage devices securely","Maintaining the AWS global backbone network","Patching the host OS for Lambda functions"],
 "Firewall rules and encryption choices are security IN the cloud. Device decommissioning, the backbone and Lambda hosts are AWS's.", k=2)
Q("H","tricky","A question asks which AWS access method does NOT require installing anything on the user's computer and still supports CLI commands. Which is BEST?",
 ["AWS CloudShell","AWS CLI","AWS SDK for Java","AWS Tools for PowerShell installed locally"],
 "CloudShell runs in the browser with the CLI preinstalled. The CLI, SDKs and PowerShell tools must be installed locally.")
