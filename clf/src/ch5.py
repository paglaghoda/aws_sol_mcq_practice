from qlib import Q, chapter, session
chapter("5")

# ---------- Session 9: EBS and AWS Backup
session(9)
Q("E","direct","Which AWS service provides persistent block storage volumes for use with Amazon EC2 instances?",
 ["Amazon EBS","Amazon S3","Amazon EFS","Amazon S3 Glacier"],
 "Elastic Block Store provides block-level volumes that attach to EC2 instances.")
Q("E","direct","Where are Amazon EBS snapshots stored?",
 ["In Amazon S3, managed by AWS","On the EC2 instance store","In the same EBS volume","On AWS Outposts"],
 "Snapshots are stored durably in S3 by AWS (not visible as your own buckets).")
Q("E","direct","Which EBS volume type is the default general purpose SSD for most workloads?",
 ["gp3","st1","sc1","io2"],
 "gp3 is the general purpose SSD, with a 3,000 IOPS baseline at any size.")
Q("E","direct","Which AWS service centrally manages and automates backups across AWS services such as Amazon EBS, Amazon RDS and Amazon EFS?",
 ["AWS Backup","Amazon S3 Lifecycle","AWS DataSync","AWS Storage Gateway"],
 "AWS Backup uses backup plans and vaults to manage backups across many services.")
Q("M","direct","An Amazon EBS volume can be attached to EC2 instances in which location?",
 ["The same Availability Zone as the volume","Any Availability Zone in the Region","Any Region","Any edge location"],
 "EBS volumes are AZ-scoped and attach only to instances in the same AZ.")
Q("M","scenario","A company needs to move an EBS volume's data to an instance in a different Availability Zone. What should it do?",
 ["Create a snapshot and create a new volume from it in the target AZ","Detach the volume and attach it directly in the other AZ","Change the volume's AZ setting","Copy the volume to CloudFront"],
 "Volumes can't cross AZs. A snapshot can be restored as a new volume in any AZ.")
Q("M","direct","Which EBS volume types can be used as boot volumes? (Select TWO.)",
 ["gp3","io2","st1","sc1","Instance store HDD"],
 "SSD types (gp2/gp3, io1/io2) can boot. HDD types st1 and sc1 can't.", k=2)
Q("M","scenario","In AWS Backup, where are the recovery points (backups) stored?",
 ["In a backup vault","In a backup plan","In an EBS volume","In an IAM role"],
 "A backup plan defines schedule and retention; the backup vault stores the recovery points.")
Q("MH","scenario","A mission-critical database on EC2 needs the highest IOPS and lowest latency EBS can offer. Which volume type should be used?",
 ["io2 Block Express","gp3","st1","sc1"],
 "io2 Block Express is built for critical, I/O-intensive databases with very high IOPS and 99.999% durability.")
Q("MH","scenario","A company stores large log files that are read sequentially and wants the lowest-cost EBS volume that still delivers high throughput. The volume will not be a boot volume. Which type fits?",
 ["st1 (Throughput Optimized HDD)","io2","gp3","sc1 (Cold HDD)"],
 "st1 suits frequently accessed, throughput-heavy sequential workloads. sc1 is for rarely accessed data.")
Q("MH","tricky","Which statement about EBS snapshots is TRUE?",
 ["Snapshots are incremental, but any single snapshot can be used to restore the full volume","Each snapshot copies the entire volume again","Snapshots can't be copied to other Regions","Deleting the first snapshot makes later ones unusable"],
 "Only changed blocks are saved, but AWS manages references so any snapshot can restore a full volume. Snapshots can be copied across Regions.")
Q("MH","scenario","A team wants to launch new EC2 instances that are identical to an existing configured server. It has a snapshot of that server's root volume. What can it do?",
 ["Create an AMI from the snapshot and launch instances from the AMI","Attach the snapshot directly to new instances","Restore the snapshot into S3 Glacier","Use the snapshot as a security group"],
 "An AMI can be created (registered) from a root-volume snapshot, then used to launch new instances.")
Q("H","tricky","An EC2 instance uses instance store volumes for its application data. The instance is stopped for maintenance. What happens to the data?",
 ["The instance store data is lost","The data is preserved, like an EBS volume","The data is automatically copied to S3","The data moves to the root EBS volume"],
 "Instance store is temporary storage on the host. Data is lost when the instance stops, terminates or the host fails.")
Q("H","scenario","An EC2 instance is terminated. It had a root EBS volume with default settings and an extra EBS data volume with default settings. What remains?",
 ["The extra data volume","Both volumes","Neither volume","Only the root volume"],
 "By default, the root volume has DeleteOnTermination = true and additional volumes have false.")
Q("H","direct","Which TWO statements about EBS encryption are TRUE? (Select TWO.)",
 ["Snapshots of an encrypted volume are encrypted","EBS encryption uses keys managed by AWS KMS","Encryption must be configured inside the operating system only","Encrypted volumes can't be attached to EC2","Encryption is only available for HDD volumes"],
 "EBS uses AES-256 with KMS keys. Encrypted volumes produce encrypted snapshots, and volumes made from those are encrypted.", k=2)

# ---------- Session 10: S3 and storage classes
session(10)
Q("E","direct","Which AWS service provides object storage with 99.999999999% (11 nines) durability?",
 ["Amazon S3","Amazon EBS","Amazon EC2 instance store","Amazon EFS One Zone"],
 "S3 is object storage designed for 11 nines of durability.")
Q("E","direct","In Amazon S3, what is a bucket?",
 ["A container for objects","A type of EC2 instance","An encryption key","A backup plan"],
 "Objects (files plus metadata) are stored in buckets.")
Q("E","direct","Which S3 storage class is designed for frequently accessed data?",
 ["S3 Standard","S3 Glacier Deep Archive","S3 One Zone-IA","S3 Glacier Flexible Retrieval"],
 "S3 Standard is the default class for frequently accessed data, with millisecond access.")
Q("E","direct","Which S3 feature keeps multiple versions of an object to protect against accidental overwrites and deletions?",
 ["Versioning","Transfer Acceleration","Static website hosting","Requester Pays"],
 "With versioning, every version is kept and earlier versions can be restored.")
Q("M","scenario","A company stores data whose access pattern is unknown and changes over time. It wants S3 to optimise storage costs automatically. Which storage class should it use?",
 ["S3 Intelligent-Tiering","S3 Standard","S3 One Zone-IA","S3 Glacier Deep Archive"],
 "Intelligent-Tiering moves objects between access tiers automatically based on usage.")
Q("M","scenario","A company must keep compliance records for 10 years at the lowest possible cost. The records are almost never accessed, and retrieval within 48 hours is acceptable. Which storage class is BEST?",
 ["S3 Glacier Deep Archive","S3 Standard-IA","S3 Glacier Instant Retrieval","S3 Intelligent-Tiering"],
 "Deep Archive is the cheapest class, with retrieval within 12 hours (Standard) or 48 hours (Bulk).")
Q("M","direct","Which S3 setting is enabled by default on new buckets and prevents bucket policies from making data public?",
 ["Block Public Access","Object Lock","Transfer Acceleration","Requester Pays"],
 "Block Public Access overrides policies and ACLs that would grant public access.")
Q("MH","scenario","Thumbnails generated from original images are accessed infrequently and can be re-created if lost. Which storage class is MOST cost-effective while still giving millisecond access?",
 ["S3 One Zone-IA","S3 Standard","S3 Glacier Deep Archive","S3 Glacier Flexible Retrieval"],
 "Re-creatable, infrequently accessed data needing fast access fits One Zone-IA, the cheapest millisecond IA option.")
Q("MH","scenario","A company wants objects moved automatically from S3 Standard to S3 Glacier Flexible Retrieval 90 days after creation, then deleted after 5 years. What should it configure?",
 ["An S3 Lifecycle configuration with a transition action and an expiration action","S3 Versioning","A bucket policy","S3 Transfer Acceleration"],
 "Lifecycle rules transition objects between classes and expire them on a schedule.")
Q("MH","tricky","Which statement about S3 bucket names and Regions is TRUE?",
 ["General purpose bucket names must be globally unique, but each bucket is created in one Region","Bucket names only need to be unique within an account","Buckets exist in all Regions at once","Bucket names must match the Region code"],
 "Bucket names share a global namespace, while the bucket and its data live in one Region.")
Q("MH","direct","Which S3 server-side encryption options can be used for objects? (Select TWO.)",
 ["SSE-S3 (keys managed by S3)","SSE-KMS (keys managed in AWS KMS)","Encryption with EC2 key pairs","Encryption through security groups","Encryption with IAM passwords"],
 "S3 supports SSE-S3 (default), SSE-KMS, DSSE-KMS and SSE-C, as well as client-side encryption.", k=2)
Q("H","tricky","A company enabled S3 Versioning and now wants to turn it off completely. What is possible?",
 ["Versioning can only be suspended; existing versions are kept","Versioning can be disabled and all old versions are removed","Versioning can be disabled only by AWS Support","Versioning turns off automatically after 30 days"],
 "Once enabled, versioning can't be returned to the unversioned state, only suspended.")
Q("H","scenario","Medical images are viewed a few times a year, but when needed they must be available immediately. The company wants lower storage cost than S3 Standard-IA. Which class fits BEST?",
 ["S3 Glacier Instant Retrieval","S3 Glacier Flexible Retrieval","S3 Glacier Deep Archive","S3 Standard"],
 "Glacier Instant Retrieval gives millisecond access for data accessed about once a quarter, at a lower storage price than Standard-IA.")
Q("H","calculation","An object is stored in S3 Standard-IA, which has a 30-day minimum storage duration, and is deleted after 12 days. For how many days of storage is the company charged?",
 ["30 days","12 days","18 days","0 days"],
 "Objects deleted before the minimum duration are charged for the full minimum: 30 days.")
Q("H","scenario","A website's bucket policy allows public read access, but visitors still receive 'Access Denied'. What is the MOST likely cause?",
 ["S3 Block Public Access is still enabled for the bucket or account","The objects are encrypted with SSE-S3","Versioning is enabled","The bucket is in a different Region from the visitors"],
 "Block Public Access overrides public bucket policies. SSE-S3 doesn't block public reads.")

# ---------- Session 11: Glacier, EFS, FSx, Storage Gateway, DataSync
session(11)
Q("E","direct","Which AWS service provides a managed NFS file system that many Linux EC2 instances can mount at the same time?",
 ["Amazon EFS","Amazon EBS","Amazon S3","AWS Storage Gateway Tape Gateway"],
 "Amazon Elastic File System is a shared, elastic NFS file system for Linux.")
Q("E","direct","Which AWS service connects on-premises applications to AWS cloud storage using standard protocols such as NFS, SMB and iSCSI?",
 ["AWS Storage Gateway","Amazon CloudFront","AWS Direct Connect","Amazon EBS"],
 "Storage Gateway is a hybrid storage service that presents file, volume and tape interfaces on premises.")
Q("E","direct","Which Amazon FSx option is designed for Windows file shares with Active Directory integration?",
 ["Amazon FSx for Windows File Server","Amazon FSx for Lustre","Amazon EFS","Amazon S3 One Zone-IA"],
 "FSx for Windows File Server provides SMB shares integrated with Active Directory.")
Q("M","scenario","A high performance computing (HPC) workload needs a very fast, parallel file system that can integrate with Amazon S3. Which service should be used?",
 ["Amazon FSx for Lustre","Amazon FSx for Windows File Server","Amazon EFS One Zone","AWS Storage Gateway Volume Gateway"],
 "FSx for Lustre is a high-performance file system for HPC and ML, with S3 integration.")
Q("M","scenario","A company wants to replace its physical tape backup library without changing its existing backup software. Which solution should it use?",
 ["AWS Storage Gateway Tape Gateway","Amazon EFS","Amazon S3 File Gateway","AWS DataSync"],
 "Tape Gateway presents a virtual tape library to existing backup software and stores tapes in S3 and Glacier.")
Q("M","scenario","A company needs to migrate 50 TB of data from an on-premises NAS to Amazon S3 over its network, with scheduling and verification. Which service is BEST?",
 ["AWS DataSync","AWS Storage Gateway Tape Gateway","Amazon CloudFront","Amazon FSx for Lustre"],
 "DataSync is an online data transfer service that uses an agent to copy NFS/SMB data to S3, EFS or FSx.")
Q("M","direct","Which Glacier Flexible Retrieval option returns data in 1 to 5 minutes?",
 ["Expedited","Standard","Bulk","Instant"],
 "Expedited takes 1–5 minutes, Standard 3–5 hours and Bulk 5–12 hours.")
Q("MH","tricky","A team plans to use a single Amazon EBS volume as shared storage for 50 Linux web servers across three Availability Zones. Which service should be recommended instead?",
 ["Amazon EFS","Amazon EBS gp3","EC2 instance store","Amazon S3 Glacier Deep Archive"],
 "EBS is tied to one AZ and generally one instance. EFS is a shared file system mounted from all AZs.")
Q("MH","scenario","On-premises applications write files to an NFS share, and the company wants those files stored as objects in Amazon S3. Which Storage Gateway type fits?",
 ["S3 File Gateway","Tape Gateway","Volume Gateway","FSx File Gateway"],
 "S3 File Gateway presents NFS/SMB shares on premises and stores the files as S3 objects.")
Q("MH","scenario","On-premises servers need iSCSI block storage volumes that are backed up to AWS, with point-in-time copies stored as EBS snapshots. Which Storage Gateway type should be used?",
 ["Volume Gateway","S3 File Gateway","Tape Gateway","FSx File Gateway"],
 "Volume Gateway presents iSCSI volumes backed by S3, with snapshots stored as EBS snapshots.")
Q("MH","direct","Which statements about Amazon EFS are TRUE? (Select TWO.)",
 ["It automatically grows and shrinks as files are added and removed","It can be mounted by many EC2 instances across multiple Availability Zones","It uses the SMB protocol for Windows","It must be provisioned with a fixed size in advance","It can only be attached to one instance at a time"],
 "EFS is elastic (pay for what you store) and shared across AZs over NFS. Windows SMB shares use FSx for Windows.", k=2)
Q("H","tricky","A company wants Windows file shares with Active Directory authentication for its EC2 instances. A team member suggests Amazon EFS. Why is this a poor choice?",
 ["EFS uses NFS for Linux; FSx for Windows File Server provides SMB with Active Directory","EFS can't be encrypted","EFS only works in a single Availability Zone","EFS is block storage"],
 "Windows SMB shares with AD integration are the job of FSx for Windows File Server.")
Q("H","scenario","Data in S3 Glacier Deep Archive is needed for an audit. The auditors can wait up to 48 hours and the company wants the lowest retrieval cost. Which retrieval option should it choose?",
 ["Bulk retrieval","Standard retrieval","Expedited retrieval","Instant retrieval"],
 "Deep Archive offers Standard (within 12 hours) and Bulk (within 48 hours). Bulk is the cheapest. Expedited isn't available for Deep Archive.")
Q("H","scenario","A remote site with very limited network bandwidth must move 200 TB to AWS as quickly as possible. Which approach is MOST appropriate according to the exam?",
 ["Use an AWS Snow Family device (Snowball) to transfer the data offline","Use AWS DataSync over the existing link","Upload with the AWS Management Console","Use Amazon CloudFront"],
 "For hundreds of terabytes over poor connectivity, offline transfer with a Snow Family device is the expected answer. AWS has limited Snowball for new customers since late 2025, but the exam still expects it.")
Q("H","direct","Which TWO statements correctly match each storage type to an AWS service? (Select TWO.)",
 ["Block storage – Amazon EBS","File storage – Amazon EFS","Object storage – Amazon EFS","Block storage – Amazon S3","File storage – Amazon S3 Glacier"],
 "Block = EBS, file = EFS (and FSx), object = S3.", k=2)
