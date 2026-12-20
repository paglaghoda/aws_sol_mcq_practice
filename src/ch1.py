from qlib import Q, chapter, session
chapter(1)

# ---------------- Session 1: exam, cloud concepts, access, core services
session(1)
Q("E","direct","Which cloud service model gives the customer the MOST control over the operating system?",
 ["Infrastructure as a Service (IaaS)","Platform as a Service (PaaS)","Software as a Service (SaaS)","Function as a Service (FaaS)"],
 "With IaaS such as Amazon EC2, the customer manages the OS and everything above it. PaaS and SaaS hide the OS from the customer.")
Q("E","direct","Amazon EC2 is an example of which cloud service model?",
 ["IaaS","PaaS","SaaS","On-premises"],
 "EC2 provides virtual servers where you manage the OS, so it is Infrastructure as a Service.")
Q("E","direct","AWS Elastic Beanstalk is BEST described as which service model?",
 ["PaaS","IaaS","SaaS","Hybrid deployment"],
 "Elastic Beanstalk provisions and manages the platform (EC2, load balancer, scaling) so you only upload code: Platform as a Service.")
Q("E","direct","Which of these is one of the six advantages of cloud computing?",
 ["Stop guessing capacity","Pay large upfront hardware costs","Manage your own data centres","Lock in to fixed capacity"],
 "The six advantages are: trade capex for variable expense, economies of scale, stop guessing capacity, speed and agility, stop spending money on data centres, and go global in minutes.")
Q("E","direct","Trading capital expense for variable expense means a company:",
 ["Pays only for the IT resources it consumes","Buys servers upfront for five years","Signs a fixed monthly contract regardless of usage","Depreciates hardware over time"],
 "Cloud converts large upfront (capital) purchases into pay-as-you-go (variable/operational) spending.")
Q("E","direct","A company runs some workloads on premises and connects them to workloads in AWS. Which deployment model is this?",
 ["Hybrid","Cloud (all-in)","On-premises (private cloud)","Multi-Region"],
 "Hybrid deployment connects on-premises infrastructure with cloud resources, for example through VPN or Direct Connect.")
Q("E","direct","Which tool lets you manage AWS services by running scripted commands from a terminal?",
 ["AWS Command Line Interface (CLI)","AWS Management Console","AWS Well-Architected Tool","AWS Marketplace"],
 "The AWS CLI is a command-line tool for scripting AWS API calls. The Console is a web interface.")
Q("E","direct","A developer wants to call AWS services from inside a Python application. What should they use?",
 ["An AWS SDK (boto3)","The AWS Management Console","AWS CloudShell only","AWS Artifact"],
 "AWS SDKs give language-specific libraries (boto3 for Python) that call the same AWS APIs from application code.")
Q("E","direct","How many questions are in the SAA-C03 exam, including unscored ones?",
 ["65","50","75","100"],
 "SAA-C03 has 65 questions: 50 scored and 15 unscored.")
Q("E","direct","Which SAA-C03 domain carries the highest weight?",
 ["Design Secure Architectures","Design Resilient Architectures","Design High-Performing Architectures","Design Cost-Optimized Architectures"],
 "Secure architectures is 30%, resilient 26%, high-performing 24% and cost-optimised 20%.")
Q("E","direct","Which AWS service is an object storage service?",
 ["Amazon S3","Amazon EBS","Amazon EC2","Amazon VPC"],
 "S3 stores objects in buckets. EBS is block storage, EC2 is compute and VPC is networking.")
Q("E","direct","Which statement about the AWS Management Console, CLI and SDKs is TRUE?",
 ["All three call the same underlying AWS APIs","Only the Console can create IAM users","The CLI does not need credentials","SDKs work only inside EC2"],
 "Every access method sends authenticated requests to the same AWS service APIs.")
Q("M","scenario","A start-up expects unpredictable traffic and does not want to over-buy servers before launch. Which cloud advantage addresses this MOST directly?",
 ["Stop guessing capacity","Benefit from massive economies of scale","Go global in minutes","Stop spending money running data centres"],
 "Elastic capacity lets the start-up scale up and down with actual demand instead of predicting peak capacity upfront.")
Q("M","scenario","A retailer wants to open a new storefront for customers in Europe and Asia within a week. Which cloud advantage is MOST relevant?",
 ["Go global in minutes","Trade fixed expense for variable expense","Stop guessing capacity","Benefit from economies of scale"],
 "Deploying to multiple AWS Regions worldwide in minutes is the 'go global in minutes' advantage.")
Q("M","tricky","A question asks for the solution with the LEAST operational overhead. Two options both meet the functional requirement: one runs on self-managed EC2 instances, the other uses a fully managed service. Which should you usually choose?",
 ["The fully managed service","The EC2-based solution, because it offers more control","Whichever is cheaper per hour, ignoring management effort","Either, because both meet the requirement"],
 "'Least operational overhead' points to managed or serverless services that remove patching, scaling and server administration.")
Q("M","tricky","A scenario asks for high availability for a web tier but says nothing about Region-level disasters. Which design is MOST likely the expected answer?",
 ["Instances across multiple Availability Zones behind a load balancer","Active-active deployment across three Regions","A single larger instance with detailed monitoring","Instances in one AZ with an Elastic IP"],
 "High availability within a Region is achieved with multiple AZs. Multi-Region is for disaster recovery and adds cost the question didn't ask for.")
Q("M","scenario","A company's order service crashes when traffic spikes because the backend cannot keep up. The company wants to buffer requests so none are lost. Which approach BEST fits?",
 ["Place an Amazon SQS queue between the front end and the backend","Increase the instance size of the backend","Add an Elastic IP to the backend","Move the backend to a Local Zone"],
 "A queue decouples the tiers: requests wait safely in SQS until the backend can process them.")
Q("M","direct","Which AWS service model split is correct for the customer's responsibilities?",
 ["IaaS: OS and above; PaaS: application and data; SaaS: mainly data and access","IaaS: only data; PaaS: OS; SaaS: hardware","IaaS: hardware; PaaS: network; SaaS: OS","All models: customer manages hardware"],
 "The further up the stack (IaaS → PaaS → SaaS), the less the customer manages.")
Q("M","scenario","A café owner wants a website running quickly but has no experience configuring servers, load balancers or scaling. Which AWS option requires the LEAST infrastructure design?",
 ["AWS Elastic Beanstalk","Amazon EC2 with a self-installed web server","Amazon EKS","AWS Outposts"],
 "Elastic Beanstalk creates the EC2 instances, load balancer and Auto Scaling for you from just your code.")
Q("M","tricky","Which phrase in a question MOST strongly suggests the answer should involve another AWS Region?",
 ["The application must keep running if an entire Region becomes unavailable","The application must survive the failure of a single data centre","Latency for users in one city must be reduced","The database must fail over automatically within the Region"],
 "Only a Region-wide failure requires a second Region. Data-centre failure is handled by multiple AZs.")
Q("M","direct","Which TWO are valid ways to authenticate AWS CLI requests? (Choose TWO.)",
 ["Access keys for an IAM user","Temporary credentials from an assumed IAM role","The root user's console password typed per command","An Elastic IP address","A security group ID"],
 "The CLI signs requests with access keys, either long-term (IAM user) or temporary (role/STS). Console passwords, IPs and SGs are not CLI credentials.", k=2)
Q("M","scenario","A company runs a nightly report that needs 200 servers for 2 hours and none for the rest of the day. Which cloud characteristic BEST reduces cost?",
 ["Elasticity: pay only for the 2 hours of capacity used","Economies of scale through Reserved Instances","Global reach through edge locations","Multi-AZ deployment"],
 "Elastic, pay-as-you-go capacity means paying for 200 servers for 2 hours, not owning 200 idle servers all day.")
Q("M","direct","In the AWS Academy café labs, what is the overall architectural goal as the labs progress?",
 ["Evolve a single-server website into a secure, highly available, multi-tier application","Move the café website from AWS back on premises","Replace every service with Lambda functions","Run the café on one large Dedicated Host"],
 "Each lab adds a Well-Architected improvement until the café is secure, scalable and highly available.")
Q("H","tricky","Two answers both meet every functional requirement. One uses a managed service at slightly higher cost; the other uses EC2 with custom scripts at slightly lower cost. The question asks for the MOST cost-effective solution. Which should you pick?",
 ["The lower-cost option, because the constraint is cost","The managed service, because managed is always correct","Neither; choose a multi-Region option","The option with more instances for safety"],
 "Always answer the constraint the question gives. Managed services win 'least overhead' questions, but 'most cost-effective' asks for the cheapest option that meets requirements.")
Q("H","scenario","An application must process uploaded files. Uploads arrive in bursts of thousands per minute, processing takes 30 seconds each, and no upload may be lost. The team has no server administrators. Which design BEST meets the requirements?",
 ["Store uploads in S3, send event notifications to SQS, and process with Lambda","Process uploads synchronously on a single large EC2 instance","Store uploads on an EBS volume and process with a cron job","Send uploads directly to an Auto Scaling group with no queue"],
 "S3 is durable, SQS buffers bursts so nothing is lost, and Lambda removes server administration. The other options lose work under spikes or need server management.")
Q("H","scenario","A company must reduce costs for a workload that runs at a steady, predictable load 24/7 for the next three years, while keeping operational effort unchanged. Which advantage of cloud computing is being applied when they commit to a usage-based discount?",
 ["Benefit from massive economies of scale","Go global in minutes","Increase speed and agility","Stop guessing capacity"],
 "Commitment discounts (Savings Plans and RIs) pass on AWS's scale-based pricing. Steady load means capacity is already known, so 'stop guessing capacity' isn't the driver.")
Q("H","tricky","A question says: 'The solution must be serverless and highly available.' Which option should be eliminated FIRST?",
 ["Two EC2 instances in different AZs behind an ALB","AWS Lambda with Amazon API Gateway","Amazon S3 static hosting behind CloudFront","AWS Fargate tasks in two AZs"],
 "The word 'serverless' eliminates any EC2-instance-based answer immediately, even if it is highly available. Lambda, S3 and Fargate are all serverless.")
Q("H","scenario","A company's IT team is moving a legacy application to AWS without code changes because of a tight deadline. Later they plan to modernise it. For the FIRST phase, which service is the BEST fit?",
 ["Amazon EC2 (lift and shift)","AWS Lambda","Amazon ECS on Fargate","Amazon S3 static website hosting"],
 "'Without code changes' plus a deadline points to rehosting on EC2. Lambda, containers and S3 hosting all need refactoring.")
Q("H","direct","Which TWO statements about the SAA-C03 exam format are TRUE? (Choose TWO.)",
 ["Some questions require selecting more than one answer","Unscored questions are mixed in and not identified","Each domain has the same weight","There is a hands-on lab section","The passing score is 650 out of 1000"],
 "SAA-C03 has multiple-choice and multiple-response questions, and 15 unidentified unscored items. Domains are weighted 30/26/24/20, and the pass mark is 720.", k=2)
Q("H","calculation","A company buys 20 servers at $6,000 each for a 3-year life and pays $500 per server per year for power and space. A comparable cloud setup costs $0.35 per server-hour, but servers only need to run 12 hours per day. Over 3 years, which is cheaper and by roughly how much? (Use 365 days/year.)",
 ["Cloud, by about $58,000","On-premises, by about $58,000","Cloud, by about $30,000","They cost about the same"],
 "On-premises: 20 × $6,000 = $120,000, plus 20 × $500 × 3 = $30,000, total $150,000. Cloud: 20 × $0.35 × 12 h × 365 × 3 = $91,980. The cloud is cheaper by about $58,000, because you only pay for the hours the servers run.")

# ---------------- Session 2: global infrastructure
session(2)
Q("E","direct","What is an AWS Availability Zone?",
 ["One or more discrete data centres with redundant power and networking within a Region","A single server rack","A geographic area containing several Regions","A CloudFront cache location"],
 "An AZ is one or more data centres with independent power, cooling and networking, connected to other AZs in the Region by low-latency links.")
Q("E","direct","What is the minimum number of Availability Zones in a newly launched AWS Region?",
 ["3","1","2","6"],
 "AWS designs new Regions with at least three AZs.")
Q("E","direct","Which AWS infrastructure component is used by Amazon CloudFront to cache content close to users?",
 ["Edge locations (points of presence)","Availability Zones","Local Zones","AWS Outposts"],
 "CloudFront serves cached content from its worldwide network of edge locations / PoPs.")
Q("E","direct","Which AWS offering runs AWS infrastructure and services in a customer's own data centre?",
 ["AWS Outposts","AWS Local Zones","AWS Wavelength","Amazon CloudFront"],
 "Outposts are AWS-managed racks installed on premises, giving the same AWS APIs locally.")
Q("E","direct","Which offering places AWS compute and storage close to large population centres for single-digit millisecond latency?",
 ["AWS Local Zones","AWS Outposts","Edge locations","AWS Organizations"],
 "Local Zones extend a Region into a metro area for ultra-low-latency applications.")
Q("E","direct","AWS Wavelength embeds AWS compute inside:",
 ["5G telecommunications networks","Customer data centres","CloudFront edge locations","Other Regions"],
 "Wavelength Zones sit inside carriers' 5G networks for ultra-low latency to mobile devices.")
Q("E","direct","What is the Region code for Asia Pacific (Mumbai)?",
 ["ap-south-1","ap-southeast-1","ap-northeast-1","in-west-1"],
 "Mumbai is ap-south-1. ap-southeast-1 is Singapore and ap-northeast-1 is Tokyo.")
Q("E","direct","By default, does data stored in an AWS Region leave that Region?",
 ["No, not unless you explicitly copy or replicate it","Yes, AWS copies all data to every Region","Yes, to the nearest Region for backup","Only for EBS volumes"],
 "AWS doesn't move customer data out of a Region unless you configure it, which supports data residency requirements.")
Q("E","direct","Which factor should usually be considered FIRST when choosing an AWS Region?",
 ["Compliance and data residency requirements","The Region's launch date","The number of edge locations worldwide","The colour of the console"],
 "If laws require data to stay in a country, that decides the Region before latency, service availability or price.")
Q("E","direct","Which TWO factors are commonly used to choose an AWS Region? (Choose TWO.)",
 ["Latency to end users","Pricing in that Region","The customer's account ID","The number of IAM users","The S3 bucket name"],
 "Choose by Compliance, Latency, Availability of services and Pricing (CLAP).", k=2)
Q("E","direct","Which service provides two static anycast IP addresses and routes traffic over the AWS global network?",
 ["AWS Global Accelerator","Amazon CloudFront","Amazon Route 53","Elastic Load Balancing"],
 "Global Accelerator gives two static anycast IPs and sends TCP/UDP traffic over AWS's network to the best endpoint.")
Q("M","scenario","A company serves images and videos to users worldwide and wants to reduce latency and load on its origin servers. Which service BEST meets this need?",
 ["Amazon CloudFront","AWS Global Accelerator","AWS Outposts","AWS Local Zones"],
 "CloudFront caches HTTP content at edge locations close to users, reducing latency and origin load.")
Q("M","scenario","A multiplayer game uses UDP and needs fast failover between Regions and fixed IP addresses for clients. Which service should be used?",
 ["AWS Global Accelerator","Amazon CloudFront","Amazon S3 Transfer Acceleration","Route 53 simple routing"],
 "Global Accelerator supports TCP and UDP, gives static IPs and fails over between Regional endpoints quickly. CloudFront is for HTTP(S) content.")
Q("M","scenario","A bank must keep all customer data within Germany by law. Its users are spread across Europe. Which Region choice is correct?",
 ["Europe (Frankfurt) eu-central-1, even if another Region has lower latency for some users","Europe (Ireland) because it is the oldest EU Region","The Region with the lowest price in Europe","Any EU Region, because the EU is one jurisdiction"],
 "Compliance comes first: the data must be stored in Germany, so the Frankfurt Region is required.")
Q("M","scenario","A media company in Los Angeles needs single-digit millisecond latency for video editing workstations running on AWS. The nearest Region adds too much latency. Which option fits BEST?",
 ["AWS Local Zones in Los Angeles","AWS Outposts in another Region","CloudFront edge caching","A multi-Region active-active deployment"],
 "Local Zones put compute in specific metro areas (Los Angeles was the first) for single-digit ms latency.")
Q("M","scenario","A hospital needs to run workloads with AWS APIs but regulations require the data to stay in its own building. Which option should it use?",
 ["AWS Outposts","AWS Local Zones","AWS Wavelength","Amazon CloudFront"],
 "Outposts runs AWS infrastructure on premises, so data stays in the customer's facility while still using AWS APIs.")
Q("M","tricky","An application must remain available if one data centre fails. Which is the MOST cost-effective design?",
 ["Deploy across two or more AZs in one Region","Deploy across two Regions in active-active","Deploy in a single AZ with larger instances","Deploy on Outposts"],
 "A data-centre failure is an AZ-level failure. Multi-AZ covers it; multi-Region is over-engineered and more expensive.")
Q("M","tricky","Account A's us-east-1a and account B's us-east-1a are:",
 ["Not necessarily the same physical AZ; use AZ IDs such as use1-az1 to compare","Always the same physical AZ","Always different physical AZs","The same AZ only within AWS Organizations"],
 "AWS maps AZ names to physical AZs independently per account. AZ IDs are consistent across accounts.")
Q("M","direct","Which statement about AWS service availability across Regions is TRUE?",
 ["Not every AWS service or instance type is available in every Region","Every service launches in all Regions on the same day","Only S3 varies by Region","Global services such as IAM must be enabled per Region"],
 "Service availability differs by Region, so check the Regional services list when choosing a Region.")
Q("M","direct","Which TWO services use AWS edge locations? (Choose TWO.)",
 ["Amazon CloudFront","Amazon Route 53","Amazon EBS","Amazon RDS","AWS Outposts"],
 "CloudFront caching and Route 53 DNS both run at edge locations (as do Global Accelerator and Shield). EBS and RDS run inside Regions.", k=2)
Q("M","scenario","A company's API is only reachable over HTTPS and returns mostly dynamic, personalised responses. Users worldwide complain about latency from TCP and TLS handshakes over long distances. The company wants to keep a single Regional deployment. Which service gives the BIGGEST improvement with the least change?",
 ["Amazon CloudFront in front of the API to terminate TLS at the edge and use AWS's network","AWS Outposts in each country","Moving to a larger EC2 instance type","AWS Local Zones in every city"],
 "Even uncached dynamic content benefits from CloudFront, because TLS terminates at the nearby edge and traffic rides AWS's backbone. Global Accelerator could also help, but it isn't offered here.")
Q("M","calculation","An application needs 6 running instances at all times, even if one AZ fails. The Region has 3 AZs and instances are spread evenly. What is the MINIMUM total number of instances?",
 ["9","6","12","18"],
 "If one of 3 AZs fails, the other 2 must still hold 6 instances, which means 3 per AZ. With 3 AZs × 3 = 9 instances in total.")
Q("M","calculation","An application needs 4 instances at all times, even if one AZ fails. Using 2 AZs with an even spread, how many instances are needed in total?",
 ["8","4","6","12"],
 "If one of 2 AZs fails, the other alone must run 4 instances, so each AZ needs 4. That's 8 in total.")
Q("H","calculation","An application needs 12 instances at all times and must survive the loss of one AZ. Which deployment uses the FEWEST total instances?",
 ["4 AZs with 4 instances each (16 total)","2 AZs with 12 instances each (24 total)","3 AZs with 6 instances each (18 total)","1 AZ with 12 instances"],
 "With N AZs, each needs 12/(N−1) instances: 2 AZs → 24, 3 AZs → 18, 4 AZs → 16. More AZs means less spare capacity. One AZ can't survive an AZ failure at all.")
Q("H","scenario","A company runs a latency-sensitive application in us-east-1. It must survive a full Region outage with an RTO of a few hours, and keep costs low during normal operation. Which approach fits BEST?",
 ["Back up data and AMIs to a second Region and restore there when needed (backup and restore / pilot light)","Run full production capacity active-active in two Regions","Deploy across three AZs in us-east-1 only","Use CloudFront to cache the entire application"],
 "Surviving a Region outage needs a second Region. An RTO of hours with low cost points to backup-and-restore or pilot light, not expensive active-active. Multi-AZ alone can't survive a Region outage.")
Q("H","tricky","A question requires 'the LOWEST latency for users in a single city' and 'data must remain on the customer's premises'. Which option satisfies BOTH?",
 ["AWS Outposts installed in the customer's facility in that city","AWS Local Zones","Amazon CloudFront","AWS Global Accelerator"],
 "Only Outposts keeps data on the customer's premises. Local Zones are AWS facilities, not customer premises.")
Q("H","scenario","A global e-commerce site serves static assets from S3 in one Region and a dynamic checkout API from ALBs in two Regions. The company wants static IPs for firewall allow-listing by enterprise customers, and automatic failover of the API between Regions within seconds. Which combination is BEST?",
 ["CloudFront for static assets and Global Accelerator in front of the two ALBs","Route 53 for static assets and CloudFront for the API","Global Accelerator for static assets and S3 Transfer Acceleration for the API","Elastic IPs on each ALB"],
 "CloudFront caches static content best. Global Accelerator gives fixed anycast IPs and fast health-based failover between Regional endpoints. ALBs can't have Elastic IPs.")
Q("H","tricky","Which statement about Regions and AZs is FALSE?",
 ["An Availability Zone can span multiple Regions","AZs in a Region are connected with low-latency links","Each Region is isolated from other Regions","An AZ can contain more than one data centre"],
 "AZs always belong to exactly one Region. All the other statements are true.")
Q("H","scenario","A gaming company wants to reduce latency for mobile players on 5G networks in specific cities to under 10 ms for an edge game server. Which option is MOST appropriate?",
 ["AWS Wavelength Zones","AWS Outposts","Amazon CloudFront","Multi-AZ deployment"],
 "Wavelength places compute inside 5G carrier networks, so traffic from mobile devices doesn't leave the carrier network.")
Q("H","scenario","A company plans to launch a new service. Users are mostly in India. Data residency rules allow storage anywhere in India. The required managed service is available in ap-south-1 but not yet in ap-south-2. Which Region should be chosen?",
 ["ap-south-1 (Mumbai)","ap-south-2 (Hyderabad), and wait for the service","us-east-1 because it has the most services","ap-southeast-1 (Singapore) for lower prices"],
 "Compliance allows both Indian Regions, latency is similar, and service availability decides it: Mumbai has the service.")
Q("H","tricky","A company wants its DNS queries answered with the lowest latency worldwide and highly available DNS. Where are Route 53 DNS queries answered from?",
 ["AWS edge locations worldwide","Only the Region where the hosted zone was created","The customer's VPC only","A single AZ chosen at creation"],
 "Route 53 is a global service answering from edge locations. Hosted zones are not tied to a Region.")
Q("H","direct","Which TWO statements correctly compare CloudFront and Global Accelerator? (Choose TWO.)",
 ["CloudFront can cache content; Global Accelerator does not cache","Global Accelerator supports non-HTTP protocols such as UDP","CloudFront provides two static anycast IP addresses","Global Accelerator stores copies of S3 objects at the edge","Both services only work within one Region"],
 "CloudFront caches HTTP(S) content. Global Accelerator proxies TCP/UDP to Regional endpoints with static IPs and caches nothing.", k=2)
Q("H","calculation","A company copies 4 TB of data from us-east-1 to eu-west-1 each month. Assume inter-Region transfer costs $0.02 per GB and 1 TB = 1,024 GB. What is the monthly data transfer cost?",
 ["About $82","About $8","About $820","$0, because transfer between Regions is free"],
 "4 × 1,024 GB = 4,096 GB × $0.02 = $81.92 per month. Data transfer between Regions is not free.")
Q("H","tricky","A solutions architect says, 'To make this highly available, put the application in two Regions.' The requirement only says the app must tolerate infrastructure failure inside one Region at minimum cost. What is the BEST response?",
 ["Use multiple AZs in one Region; multi-Region adds cost and complexity not required","Agree; multi-Region is always required for HA","Use a single AZ with automatic instance recovery","Use Local Zones in place of AZs"],
 "Within-Region failures (an AZ or data centre) are handled by Multi-AZ, which is cheaper. Multi-Region is for Region-level DR.")
Q("H","scenario","A company needs to show auditors exactly which physical AZs its workloads use across five AWS accounts so it can prove spread across facilities. What should it compare?",
 ["AZ IDs (for example use1-az1, use1-az2)","AZ names (for example us-east-1a)","Region names only","Subnet CIDR ranges"],
 "AZ names map differently in each account. AZ IDs identify the same physical location across accounts.")
Q("H","tricky","An exam option says: 'Use Amazon CloudFront to cache the MySQL database close to users.' Why is this wrong?",
 ["CloudFront caches HTTP(S) web content, not database connections","CloudFront only works in us-east-1","CloudFront requires Outposts","CloudFront can't be used with S3"],
 "CloudFront is a CDN for web content. Database read latency is solved with read replicas or ElastiCache, not CloudFront.")
Q("H","scenario","A company runs a stateless web app in one Region across 3 AZs. Management now wants the app to keep serving users if the whole Region fails, with recovery in under a minute and no data loss for user sessions, which are stored in a database. Which design BEST meets this?",
 ["Run active-active in two Regions with a globally replicated database and health-checked routing","Add a fourth AZ in the same Region","Take nightly snapshots and copy them to another Region","Put CloudFront in front of the single-Region deployment"],
 "Sub-minute recovery from a Region failure with no data loss needs both Regions live (active-active) and continuously replicated data. Snapshots are slow and lose data; more AZs don't survive a Region outage.")
Q("H","direct","Which TWO statements about the AWS Global Infrastructure map demo are correct? (Choose TWO.)",
 ["It shows both launched Regions and announced (planned) Regions","It shows that edge locations far outnumber Regions","It shows each customer's EC2 instances","It lets you move a workload between Regions","It lists the IAM users in each Region"],
 "The public map shows Regions (current and planned), AZ counts and the edge network. It has no account-specific data or controls.", k=2)
Q("M","tricky","Which is NOT a reason to choose one AWS Region over another?",
 ["The name of the IAM users who will use it","Latency to customers","Data sovereignty laws","Service availability and pricing"],
 "IAM is global, so user names have nothing to do with Region choice.")
Q("M","direct","Amazon CloudFront content is cached at edge locations. What is the term for the source location CloudFront fetches content from?",
 ["Origin","Endpoint group","Mount target","Instance profile"],
 "An origin (for example an S3 bucket or ALB) is where CloudFront gets content when it isn't already cached at the edge.")
