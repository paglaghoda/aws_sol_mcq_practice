from qlib import Q, chapter, session
chapter("2")

# ---------- Session 3: deployment models and AWS CAF
session(3)
Q("E","direct","A company runs some applications in its own data centre and connects them to applications running on AWS. Which deployment model is this?",
 ["Hybrid","Cloud (all-in)","On-premises (private cloud)","Edge-only"],
 "Hybrid deployment connects cloud resources with on-premises infrastructure.")
Q("E","direct","How many perspectives does the AWS Cloud Adoption Framework (AWS CAF) have?",
 ["6","4","5","8"],
 "Business, People, Governance, Platform, Security and Operations.")
Q("E","direct","Which AWS CAF perspective focuses on training staff and changing organisational culture?",
 ["People","Business","Platform","Operations"],
 "The People perspective covers culture, skills, training and organisational change.")
Q("E","direct","Which of the following are technical perspectives of the AWS CAF? (Select TWO.)",
 ["Platform","Security","Business","People","Governance"],
 "Technical: Platform, Security, Operations. Business capabilities: Business, People, Governance.", k=2)
Q("M","scenario","During a migration, a company wants to make sure cloud spending stays within budget and that project risks are tracked. Which AWS CAF perspective addresses this?",
 ["Governance","Platform","People","Operations"],
 "Governance covers programme management, risk and cost control.")
Q("M","scenario","A company's architects are designing the network, landing zone and compute architecture for workloads moving to AWS. Which AWS CAF perspective does this belong to?",
 ["Platform","Business","Governance","People"],
 "The Platform perspective covers designing and building the cloud platform's architecture.")
Q("M","scenario","After migrating, a company wants to monitor application health and respond to incidents to meet agreed service levels. Which AWS CAF perspective applies?",
 ["Operations","Security","Governance","Business"],
 "Operations ensures cloud services are delivered at levels agreed with the business: monitoring, incidents, health.")
Q("MH","direct","What is the correct order of the phases in the AWS CAF cloud transformation journey?",
 ["Envision, Align, Launch, Scale","Align, Envision, Scale, Launch","Plan, Build, Run, Optimise","Assess, Mobilise, Migrate, Modernise"],
 "The CAF journey is Envision → Align → Launch → Scale. 'Assess, Mobilise, Migrate' is the migration process, a common distractor.")
Q("MH","tricky","A CFO wants to show how a cloud migration will increase revenue and reduce costs. Which AWS CAF perspective is MOST relevant?",
 ["Business","Governance","People","Operations"],
 "Linking cloud investment to business outcomes such as revenue is the Business perspective. Governance is about managing risk and cost controls during the programme.")
Q("MH","scenario","A government agency must keep certain systems on premises for regulatory reasons but wants to use AWS for its public website. Which deployment model fits?",
 ["Hybrid","Cloud (all-in)","On-premises only","Multi-Region"],
 "Keeping some systems on premises while using AWS for others is hybrid.")
Q("H","tricky","Which statement about deployment models is FALSE?",
 ["A hybrid deployment means using two different public cloud providers","An all-in cloud deployment runs every component in the cloud","On-premises (private cloud) uses virtualisation in the company's own data centre","Hybrid deployments often connect through VPN or AWS Direct Connect"],
 "Hybrid means cloud plus on-premises. Using two cloud providers is multi-cloud, a different concept.")
Q("H","scenario","A company's CISO wants to make sure data is protected, identities are managed and threats are detected during the cloud migration. Which AWS CAF perspective covers these concerns?",
 ["Security","Governance","Platform","Operations"],
 "The Security perspective covers confidentiality, integrity and availability: identity, data protection, detection and incident response.")
Q("H","scenario","An IT director notices that operations staff lack cloud skills and new job roles are needed. Budget tracking is already in place. Which AWS CAF perspective should the director focus on?",
 ["People","Governance","Business","Platform"],
 "Skills gaps and new roles are People concerns. Budget tracking (Governance) is already handled.")

# ---------- Session 4: IaaS, PaaS, SaaS
session(4)
Q("E","direct","Which cloud service model gives the customer the MOST control over the operating system?",
 ["Infrastructure as a Service (IaaS)","Platform as a Service (PaaS)","Software as a Service (SaaS)","Function as a Service (FaaS)"],
 "With IaaS such as EC2, the customer manages the OS and everything above it.")
Q("E","direct","Amazon EC2 is an example of which cloud service model?",
 ["IaaS","PaaS","SaaS","On-premises"],
 "EC2 provides virtual servers where you manage the OS: Infrastructure as a Service.")
Q("E","direct","Which AWS service is an example of Platform as a Service (PaaS)?",
 ["AWS Elastic Beanstalk","Amazon EC2","Amazon EBS","Amazon VPC"],
 "Elastic Beanstalk lets you upload code while AWS manages the platform.")
Q("E","direct","Which cloud service model requires the LEAST management effort from the customer?",
 ["SaaS","IaaS","PaaS","On-premises"],
 "With SaaS, the provider runs the complete application; the customer just uses it and manages its own data and settings.")
Q("M","scenario","A company wants to use a fully hosted email service that its staff access through a browser, without managing any servers or software. Which service model is this?",
 ["SaaS","IaaS","PaaS","Hybrid"],
 "Using finished software delivered over the internet is SaaS (for example Amazon WorkMail).")
Q("M","direct","In the PaaS model, which layer does the CUSTOMER manage?",
 ["The application code and data","The operating system","The physical servers","The runtime and middleware"],
 "In PaaS, the provider manages the OS, runtime and infrastructure. The customer manages the app and its data.")
Q("M","scenario","A team wants to deploy a Node.js application by uploading code. AWS should handle provisioning, load balancing and scaling. Which option fits BEST?",
 ["AWS Elastic Beanstalk","Amazon EC2 instances configured manually","Amazon WorkMail","AWS Outposts"],
 "Elastic Beanstalk is the AWS PaaS that deploys uploaded code and manages capacity and scaling.")
Q("MH","tricky","Who is responsible for the customer's data in a SaaS model?",
 ["The customer","The SaaS provider only","Nobody, because SaaS has no data","The cloud's underlying IaaS provider"],
 "The customer always owns and is responsible for its data, in every service model.")
Q("MH","direct","Which of the following correctly matches each AWS service to a service model? (Select TWO.)",
 ["Amazon EC2 – IaaS","AWS Elastic Beanstalk – PaaS","Amazon WorkMail – IaaS","Amazon EC2 – SaaS","AWS Elastic Beanstalk – SaaS"],
 "EC2 is IaaS and Beanstalk is PaaS. WorkMail is SaaS.", k=2)
Q("H","tricky","Amazon RDS patches the database engine and operating system for customers, but customers still manage their data, users and network access. Which description is MOST accurate?",
 ["A managed service that behaves like PaaS","Pure IaaS, because it runs on EC2","SaaS, because AWS runs everything","An on-premises deployment"],
 "RDS is a managed (PaaS-like) service: AWS manages the platform, the customer manages the database contents and access.")
Q("H","scenario","A company needs full control of a custom operating system configuration and a specialised kernel module for its application. Which service model must it use?",
 ["IaaS","PaaS","SaaS","Serverless (FaaS)"],
 "Only IaaS gives control of the OS and kernel. PaaS, SaaS and serverless hide the OS.")
Q("H","tricky","If forced to choose between IaaS and PaaS, how would AWS Lambda usually be classified, and why?",
 ["Closer to PaaS, because AWS manages the servers and runtime and you provide only code","IaaS, because it runs on servers","IaaS, because you manage the operating system","SaaS, because it is finished software"],
 "Lambda is serverless (FaaS). Like PaaS, you supply code while AWS manages the OS, runtime and scaling.")
