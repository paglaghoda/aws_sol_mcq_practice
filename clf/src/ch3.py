from qlib import Q, chapter, session
chapter("3")
session(5)

Q("E","direct","What is an AWS Availability Zone?",
 ["One or more discrete data centres with redundant power, networking and connectivity in a Region","A single server rack","A group of Regions","A CloudFront cache"],
 "An AZ is one or more isolated data centres within a Region.")
Q("E","direct","What is the minimum number of Availability Zones in an AWS Region?",
 ["3","1","2","5"],
 "AWS Regions are built with at least three AZs.")
Q("E","direct","Which AWS service uses edge locations to deliver content to users with low latency?",
 ["Amazon CloudFront","Amazon EC2","Amazon RDS","Amazon EBS"],
 "CloudFront is AWS's content delivery network, serving cached content from edge locations.")
Q("E","direct","In which year did AWS launch Amazon S3 and Amazon EC2 as public services?",
 ["2006","2002","2010","2014"],
 "S3 launched in March 2006 and EC2 in August 2006.")
Q("E","direct","Which factor should usually be considered FIRST when selecting an AWS Region?",
 ["Data governance and legal compliance requirements","The number of edge locations worldwide","The Region's launch date","The size of the Region's data centres"],
 "Compliance requirements can rule Regions in or out before latency, service availability or price are compared.")
Q("M","scenario","A company wants its application to keep running if a single data centre fails. What should it do?",
 ["Deploy the application across multiple Availability Zones","Deploy the application in a single larger instance","Deploy the application to an edge location","Use a Local Zone only"],
 "High availability within a Region is achieved by spreading resources across multiple AZs.")
Q("M","scenario","A gaming company needs single-digit millisecond latency for users in a large city that does not have an AWS Region. Which AWS infrastructure offering should it use?",
 ["AWS Local Zones","Additional Availability Zones","AWS Organizations","Amazon S3 Glacier"],
 "Local Zones place compute and storage close to large population centres for very low latency.")
Q("M","direct","Which of the following are valid considerations when choosing an AWS Region? (Select TWO.)",
 ["Latency to end users","Pricing of services in the Region","The number of IAM users in the account","The AWS account's root email address","The colour of the console theme"],
 "Choose a Region by compliance, latency, service availability and pricing. IAM is global.", k=2)
Q("M","direct","Which statement about AWS Regions is TRUE?",
 ["Data stored in a Region does not leave it unless the customer moves or replicates it","All Regions offer exactly the same services","Regions share Availability Zones with neighbouring Regions","An edge location is a type of Region"],
 "Regions are isolated, and AWS doesn't move customer data out of a Region without the customer's action. Service availability varies.")
Q("M","direct","Which AWS service category includes Amazon CloudFront and Amazon Route 53?",
 ["Networking and content delivery","Compute","Storage","Machine learning"],
 "CloudFront (CDN) and Route 53 (DNS) are networking and content delivery services.")
Q("MH","tricky","Which statement about Availability Zones is FALSE?",
 ["An Availability Zone is always exactly one data centre","AZs in a Region are connected by low-latency links","AZs are physically separated from each other","Deploying across AZs improves fault tolerance"],
 "An AZ can contain one or more data centres, so 'always exactly one' is false.")
Q("MH","scenario","A company's users are mainly in India, and Indian regulations require that their personal data stays in the country. Another Region outside India is 10% cheaper. Which Region should the company choose?",
 ["An AWS Region in India, such as Mumbai (ap-south-1)","The cheaper Region outside India","The Region with the most services worldwide","Any Region, because data residency doesn't apply to the cloud"],
 "Compliance comes before price. The data must stay in India, so an Indian Region is required.")
Q("MH","tricky","A company wants to recover if an entire AWS Region becomes unavailable. Which approach is required?",
 ["Replicate data and resources to a second AWS Region","Deploy across three Availability Zones in the same Region","Use more edge locations","Use a larger EC2 instance type"],
 "Multiple AZs protect against data centre failures. Only a second Region protects against a full Region outage.")
Q("MH","direct","Which AWS services run at edge locations? (Select TWO.)",
 ["Amazon CloudFront","Amazon Route 53","Amazon RDS","Amazon EBS","AWS Elastic Beanstalk"],
 "CloudFront and Route 53 (also AWS Shield and Global Accelerator) use edge locations.", k=2)
Q("MH","scenario","A company needs AWS infrastructure and services to run inside its own on-premises data centre with the same APIs used in the cloud. Which offering should it use?",
 ["AWS Outposts","AWS Local Zones","Amazon CloudFront","AWS Wavelength"],
 "Outposts brings AWS-managed infrastructure into the customer's own facility.")
Q("H","tricky","A solutions engineer proposes running the company's EC2 web servers directly in CloudFront edge locations to reduce latency. Why is this incorrect?",
 ["Edge locations cache and deliver content but do not run customers' EC2 instances","Edge locations are only in us-east-1","CloudFront can't be used with web servers","EC2 instances can only run in Local Zones"],
 "EC2 runs in Regions (and Local Zones/Outposts). Edge locations cache content in front of an origin such as EC2 or S3.")
Q("H","calculation","An application needs at least 4 running EC2 instances even if one Availability Zone fails. The instances are spread evenly across 2 AZs. What is the MINIMUM total number of instances?",
 ["8","4","6","2"],
 "If one of the 2 AZs fails, the other must hold all 4 instances. So each AZ needs 4, giving 8 in total.")
Q("H","calculation","An application needs at least 6 running instances even if one of 3 Availability Zones fails. Instances are spread evenly. What is the MINIMUM total number of instances?",
 ["9","6","12","18"],
 "After one AZ fails, 2 AZs must hold 6 instances, so 3 per AZ. That's 3 × 3 = 9 in total.")
Q("H","scenario","A company needs a service that is available in only some AWS Regions. Its users are in Europe, and two EU Regions meet its compliance rules, but only one offers the service. What should decide the Region?",
 ["Service availability: choose the compliant Region that offers the service","The lower price of the other Region","The Region closest to the company's headquarters regardless of service","Always us-east-1"],
 "Once compliance narrows the choice, the required service must actually be available in that Region.")
Q("H","direct","Which TWO statements about AWS global infrastructure are TRUE? (Select TWO.)",
 ["Edge locations far outnumber AWS Regions","Each Region is isolated from other Regions","Availability Zones can span two Regions","Local Zones are a type of AWS support plan","All AWS services are Regional"],
 "There are many more edge locations than Regions, and Regions are isolated. AZs belong to one Region, and some services (IAM, Route 53) are global.", k=2)
