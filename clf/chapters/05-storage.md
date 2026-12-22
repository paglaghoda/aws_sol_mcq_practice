# Chapter 5: Storage: EBS, S3, Glacier, EFS and hybrid

45 questions. Click **Show answer** to check yourself.

## Easy

### CLF-5001 · direct · Amazon EBS and AWS Backup

Which AWS service provides persistent block storage volumes for use with Amazon EC2 instances?

- **A.** Amazon EBS
- **B.** Amazon S3 Glacier
- **C.** Amazon EFS
- **D.** Amazon S3

<details><summary>Show answer</summary>

**Answer: A**

Elastic Block Store provides block-level volumes that attach to EC2 instances.

</details>

### CLF-5002 · direct · Amazon EBS and AWS Backup

Where are Amazon EBS snapshots stored?

- **A.** On AWS Outposts
- **B.** In Amazon S3, managed by AWS
- **C.** On the EC2 instance store
- **D.** In the same EBS volume

<details><summary>Show answer</summary>

**Answer: B**

Snapshots are stored durably in S3 by AWS (not visible as your own buckets).

</details>

### CLF-5003 · direct · Amazon EBS and AWS Backup

Which EBS volume type is the default general purpose SSD for most workloads?

- **A.** gp3
- **B.** st1
- **C.** io2
- **D.** sc1

<details><summary>Show answer</summary>

**Answer: A**

gp3 is the general purpose SSD, with a 3,000 IOPS baseline at any size.

</details>

### CLF-5004 · direct · Amazon EBS and AWS Backup

Which AWS service centrally manages and automates backups across AWS services such as Amazon EBS, Amazon RDS and Amazon EFS?

- **A.** AWS DataSync
- **B.** AWS Storage Gateway
- **C.** Amazon S3 Lifecycle
- **D.** AWS Backup

<details><summary>Show answer</summary>

**Answer: D**

AWS Backup uses backup plans and vaults to manage backups across many services.

</details>

### CLF-5016 · direct · Amazon S3 and storage classes

Which AWS service provides object storage with 99.999999999% (11 nines) durability?

- **A.** Amazon S3
- **B.** Amazon EFS One Zone
- **C.** Amazon EBS
- **D.** Amazon EC2 instance store

<details><summary>Show answer</summary>

**Answer: A**

S3 is object storage designed for 11 nines of durability.

</details>

### CLF-5017 · direct · Amazon S3 and storage classes

In Amazon S3, what is a bucket?

- **A.** A backup plan
- **B.** An encryption key
- **C.** A type of EC2 instance
- **D.** A container for objects

<details><summary>Show answer</summary>

**Answer: D**

Objects (files plus metadata) are stored in buckets.

</details>

### CLF-5018 · direct · Amazon S3 and storage classes

Which S3 storage class is designed for frequently accessed data?

- **A.** S3 Glacier Deep Archive
- **B.** S3 Standard
- **C.** S3 Glacier Flexible Retrieval
- **D.** S3 One Zone-IA

<details><summary>Show answer</summary>

**Answer: B**

S3 Standard is the default class for frequently accessed data, with millisecond access.

</details>

### CLF-5019 · direct · Amazon S3 and storage classes

Which S3 feature keeps multiple versions of an object to protect against accidental overwrites and deletions?

- **A.** Versioning
- **B.** Requester Pays
- **C.** Static website hosting
- **D.** Transfer Acceleration

<details><summary>Show answer</summary>

**Answer: A**

With versioning, every version is kept and earlier versions can be restored.

</details>

### CLF-5031 · direct · Glacier, EFS, FSx and Storage Gateway

Which AWS service provides a managed NFS file system that many Linux EC2 instances can mount at the same time?

- **A.** AWS Storage Gateway Tape Gateway
- **B.** Amazon S3
- **C.** Amazon EBS
- **D.** Amazon EFS

<details><summary>Show answer</summary>

**Answer: D**

Amazon Elastic File System is a shared, elastic NFS file system for Linux.

</details>

### CLF-5032 · direct · Glacier, EFS, FSx and Storage Gateway

Which AWS service connects on-premises applications to AWS cloud storage using standard protocols such as NFS, SMB and iSCSI?

- **A.** AWS Direct Connect
- **B.** Amazon CloudFront
- **C.** AWS Storage Gateway
- **D.** Amazon EBS

<details><summary>Show answer</summary>

**Answer: C**

Storage Gateway is a hybrid storage service that presents file, volume and tape interfaces on premises.

</details>

### CLF-5033 · direct · Glacier, EFS, FSx and Storage Gateway

Which Amazon FSx option is designed for Windows file shares with Active Directory integration?

- **A.** Amazon FSx for Lustre
- **B.** Amazon S3 One Zone-IA
- **C.** Amazon FSx for Windows File Server
- **D.** Amazon EFS

<details><summary>Show answer</summary>

**Answer: C**

FSx for Windows File Server provides SMB shares integrated with Active Directory.

</details>

## Medium

### CLF-5005 · direct · Amazon EBS and AWS Backup

An Amazon EBS volume can be attached to EC2 instances in which location?

- **A.** Any edge location
- **B.** The same Availability Zone as the volume
- **C.** Any Availability Zone in the Region
- **D.** Any Region

<details><summary>Show answer</summary>

**Answer: B**

EBS volumes are AZ-scoped and attach only to instances in the same AZ.

</details>

### CLF-5006 · scenario · Amazon EBS and AWS Backup

A company needs to move an EBS volume's data to an instance in a different Availability Zone. What should it do?

- **A.** Detach the volume and attach it directly in the other AZ
- **B.** Copy the volume to CloudFront
- **C.** Create a snapshot and create a new volume from it in the target AZ
- **D.** Change the volume's AZ setting

<details><summary>Show answer</summary>

**Answer: C**

Volumes can't cross AZs. A snapshot can be restored as a new volume in any AZ.

</details>

### CLF-5007 · direct · Amazon EBS and AWS Backup

Which EBS volume types can be used as boot volumes? (Select TWO.)

- **A.** gp3
- **B.** Instance store HDD
- **C.** st1
- **D.** io2
- **E.** sc1

<details><summary>Show answer</summary>

**Answer: A, D**

SSD types (gp2/gp3, io1/io2) can boot. HDD types st1 and sc1 can't.

</details>

### CLF-5008 · scenario · Amazon EBS and AWS Backup

In AWS Backup, where are the recovery points (backups) stored?

- **A.** In an EBS volume
- **B.** In a backup plan
- **C.** In a backup vault
- **D.** In an IAM role

<details><summary>Show answer</summary>

**Answer: C**

A backup plan defines schedule and retention; the backup vault stores the recovery points.

</details>

### CLF-5020 · scenario · Amazon S3 and storage classes

A company stores data whose access pattern is unknown and changes over time. It wants S3 to optimise storage costs automatically. Which storage class should it use?

- **A.** S3 Standard
- **B.** S3 Intelligent-Tiering
- **C.** S3 Glacier Deep Archive
- **D.** S3 One Zone-IA

<details><summary>Show answer</summary>

**Answer: B**

Intelligent-Tiering moves objects between access tiers automatically based on usage.

</details>

### CLF-5021 · scenario · Amazon S3 and storage classes

A company must keep compliance records for 10 years at the lowest possible cost. The records are almost never accessed, and retrieval within 48 hours is acceptable. Which storage class is BEST?

- **A.** S3 Glacier Instant Retrieval
- **B.** S3 Glacier Deep Archive
- **C.** S3 Standard-IA
- **D.** S3 Intelligent-Tiering

<details><summary>Show answer</summary>

**Answer: B**

Deep Archive is the cheapest class, with retrieval within 12 hours (Standard) or 48 hours (Bulk).

</details>

### CLF-5022 · direct · Amazon S3 and storage classes

Which S3 setting is enabled by default on new buckets and prevents bucket policies from making data public?

- **A.** Transfer Acceleration
- **B.** Block Public Access
- **C.** Requester Pays
- **D.** Object Lock

<details><summary>Show answer</summary>

**Answer: B**

Block Public Access overrides policies and ACLs that would grant public access.

</details>

### CLF-5034 · scenario · Glacier, EFS, FSx and Storage Gateway

A high performance computing (HPC) workload needs a very fast, parallel file system that can integrate with Amazon S3. Which service should be used?

- **A.** AWS Storage Gateway Volume Gateway
- **B.** Amazon FSx for Windows File Server
- **C.** Amazon FSx for Lustre
- **D.** Amazon EFS One Zone

<details><summary>Show answer</summary>

**Answer: C**

FSx for Lustre is a high-performance file system for HPC and ML, with S3 integration.

</details>

### CLF-5035 · scenario · Glacier, EFS, FSx and Storage Gateway

A company wants to replace its physical tape backup library without changing its existing backup software. Which solution should it use?

- **A.** Amazon EFS
- **B.** AWS Storage Gateway Tape Gateway
- **C.** AWS DataSync
- **D.** Amazon S3 File Gateway

<details><summary>Show answer</summary>

**Answer: B**

Tape Gateway presents a virtual tape library to existing backup software and stores tapes in S3 and Glacier.

</details>

### CLF-5036 · scenario · Glacier, EFS, FSx and Storage Gateway

A company needs to migrate 50 TB of data from an on-premises NAS to Amazon S3 over its network, with scheduling and verification. Which service is BEST?

- **A.** Amazon CloudFront
- **B.** AWS Storage Gateway Tape Gateway
- **C.** Amazon FSx for Lustre
- **D.** AWS DataSync

<details><summary>Show answer</summary>

**Answer: D**

DataSync is an online data transfer service that uses an agent to copy NFS/SMB data to S3, EFS or FSx.

</details>

### CLF-5037 · direct · Glacier, EFS, FSx and Storage Gateway

Which Glacier Flexible Retrieval option returns data in 1 to 5 minutes?

- **A.** Instant
- **B.** Expedited
- **C.** Bulk
- **D.** Standard

<details><summary>Show answer</summary>

**Answer: B**

Expedited takes 1–5 minutes, Standard 3–5 hours and Bulk 5–12 hours.

</details>

## Medium hard

### CLF-5009 · scenario · Amazon EBS and AWS Backup

A mission-critical database on EC2 needs the highest IOPS and lowest latency EBS can offer. Which volume type should be used?

- **A.** gp3
- **B.** st1
- **C.** io2 Block Express
- **D.** sc1

<details><summary>Show answer</summary>

**Answer: C**

io2 Block Express is built for critical, I/O-intensive databases with very high IOPS and 99.999% durability.

</details>

### CLF-5010 · scenario · Amazon EBS and AWS Backup

A company stores large log files that are read sequentially and wants the lowest-cost EBS volume that still delivers high throughput. The volume will not be a boot volume. Which type fits?

- **A.** st1 (Throughput Optimized HDD)
- **B.** sc1 (Cold HDD)
- **C.** gp3
- **D.** io2

<details><summary>Show answer</summary>

**Answer: A**

st1 suits frequently accessed, throughput-heavy sequential workloads. sc1 is for rarely accessed data.

</details>

### CLF-5011 · tricky · Amazon EBS and AWS Backup

Which statement about EBS snapshots is TRUE?

- **A.** Snapshots are incremental, but any single snapshot can be used to restore the full volume
- **B.** Deleting the first snapshot makes later ones unusable
- **C.** Snapshots can't be copied to other Regions
- **D.** Each snapshot copies the entire volume again

<details><summary>Show answer</summary>

**Answer: A**

Only changed blocks are saved, but AWS manages references so any snapshot can restore a full volume. Snapshots can be copied across Regions.

</details>

### CLF-5012 · scenario · Amazon EBS and AWS Backup

A team wants to launch new EC2 instances that are identical to an existing configured server. It has a snapshot of that server's root volume. What can it do?

- **A.** Create an AMI from the snapshot and launch instances from the AMI
- **B.** Attach the snapshot directly to new instances
- **C.** Restore the snapshot into S3 Glacier
- **D.** Use the snapshot as a security group

<details><summary>Show answer</summary>

**Answer: A**

An AMI can be created (registered) from a root-volume snapshot, then used to launch new instances.

</details>

### CLF-5023 · scenario · Amazon S3 and storage classes

Thumbnails generated from original images are accessed infrequently and can be re-created if lost. Which storage class is MOST cost-effective while still giving millisecond access?

- **A.** S3 Glacier Deep Archive
- **B.** S3 Glacier Flexible Retrieval
- **C.** S3 One Zone-IA
- **D.** S3 Standard

<details><summary>Show answer</summary>

**Answer: C**

Re-creatable, infrequently accessed data needing fast access fits One Zone-IA, the cheapest millisecond IA option.

</details>

### CLF-5024 · scenario · Amazon S3 and storage classes

A company wants objects moved automatically from S3 Standard to S3 Glacier Flexible Retrieval 90 days after creation, then deleted after 5 years. What should it configure?

- **A.** S3 Transfer Acceleration
- **B.** An S3 Lifecycle configuration with a transition action and an expiration action
- **C.** A bucket policy
- **D.** S3 Versioning

<details><summary>Show answer</summary>

**Answer: B**

Lifecycle rules transition objects between classes and expire them on a schedule.

</details>

### CLF-5025 · tricky · Amazon S3 and storage classes

Which statement about S3 bucket names and Regions is TRUE?

- **A.** Bucket names must match the Region code
- **B.** General purpose bucket names must be globally unique, but each bucket is created in one Region
- **C.** Bucket names only need to be unique within an account
- **D.** Buckets exist in all Regions at once

<details><summary>Show answer</summary>

**Answer: B**

Bucket names share a global namespace, while the bucket and its data live in one Region.

</details>

### CLF-5026 · direct · Amazon S3 and storage classes

Which S3 server-side encryption options can be used for objects? (Select TWO.)

- **A.** SSE-KMS (keys managed in AWS KMS)
- **B.** Encryption with EC2 key pairs
- **C.** Encryption through security groups
- **D.** SSE-S3 (keys managed by S3)
- **E.** Encryption with IAM passwords

<details><summary>Show answer</summary>

**Answer: A, D**

S3 supports SSE-S3 (default), SSE-KMS, DSSE-KMS and SSE-C, as well as client-side encryption.

</details>

### CLF-5038 · tricky · Glacier, EFS, FSx and Storage Gateway

A team plans to use a single Amazon EBS volume as shared storage for 50 Linux web servers across three Availability Zones. Which service should be recommended instead?

- **A.** EC2 instance store
- **B.** Amazon S3 Glacier Deep Archive
- **C.** Amazon EBS gp3
- **D.** Amazon EFS

<details><summary>Show answer</summary>

**Answer: D**

EBS is tied to one AZ and generally one instance. EFS is a shared file system mounted from all AZs.

</details>

### CLF-5039 · scenario · Glacier, EFS, FSx and Storage Gateway

On-premises applications write files to an NFS share, and the company wants those files stored as objects in Amazon S3. Which Storage Gateway type fits?

- **A.** Tape Gateway
- **B.** S3 File Gateway
- **C.** FSx File Gateway
- **D.** Volume Gateway

<details><summary>Show answer</summary>

**Answer: B**

S3 File Gateway presents NFS/SMB shares on premises and stores the files as S3 objects.

</details>

### CLF-5040 · scenario · Glacier, EFS, FSx and Storage Gateway

On-premises servers need iSCSI block storage volumes that are backed up to AWS, with point-in-time copies stored as EBS snapshots. Which Storage Gateway type should be used?

- **A.** S3 File Gateway
- **B.** Volume Gateway
- **C.** Tape Gateway
- **D.** FSx File Gateway

<details><summary>Show answer</summary>

**Answer: B**

Volume Gateway presents iSCSI volumes backed by S3, with snapshots stored as EBS snapshots.

</details>

### CLF-5041 · direct · Glacier, EFS, FSx and Storage Gateway

Which statements about Amazon EFS are TRUE? (Select TWO.)

- **A.** It must be provisioned with a fixed size in advance
- **B.** It uses the SMB protocol for Windows
- **C.** It can only be attached to one instance at a time
- **D.** It automatically grows and shrinks as files are added and removed
- **E.** It can be mounted by many EC2 instances across multiple Availability Zones

<details><summary>Show answer</summary>

**Answer: D, E**

EFS is elastic (pay for what you store) and shared across AZs over NFS. Windows SMB shares use FSx for Windows.

</details>

## Hard

### CLF-5013 · tricky · Amazon EBS and AWS Backup

An EC2 instance uses instance store volumes for its application data. The instance is stopped for maintenance. What happens to the data?

- **A.** The data moves to the root EBS volume
- **B.** The instance store data is lost
- **C.** The data is automatically copied to S3
- **D.** The data is preserved, like an EBS volume

<details><summary>Show answer</summary>

**Answer: B**

Instance store is temporary storage on the host. Data is lost when the instance stops, terminates or the host fails.

</details>

### CLF-5014 · scenario · Amazon EBS and AWS Backup

An EC2 instance is terminated. It had a root EBS volume with default settings and an extra EBS data volume with default settings. What remains?

- **A.** Only the root volume
- **B.** The extra data volume
- **C.** Both volumes
- **D.** Neither volume

<details><summary>Show answer</summary>

**Answer: B**

By default, the root volume has DeleteOnTermination = true and additional volumes have false.

</details>

### CLF-5015 · direct · Amazon EBS and AWS Backup

Which TWO statements about EBS encryption are TRUE? (Select TWO.)

- **A.** Encryption is only available for HDD volumes
- **B.** EBS encryption uses keys managed by AWS KMS
- **C.** Snapshots of an encrypted volume are encrypted
- **D.** Encryption must be configured inside the operating system only
- **E.** Encrypted volumes can't be attached to EC2

<details><summary>Show answer</summary>

**Answer: B, C**

EBS uses AES-256 with KMS keys. Encrypted volumes produce encrypted snapshots, and volumes made from those are encrypted.

</details>

### CLF-5027 · tricky · Amazon S3 and storage classes

A company enabled S3 Versioning and now wants to turn it off completely. What is possible?

- **A.** Versioning can be disabled and all old versions are removed
- **B.** Versioning can be disabled only by AWS Support
- **C.** Versioning can only be suspended; existing versions are kept
- **D.** Versioning turns off automatically after 30 days

<details><summary>Show answer</summary>

**Answer: C**

Once enabled, versioning can't be returned to the unversioned state, only suspended.

</details>

### CLF-5028 · scenario · Amazon S3 and storage classes

Medical images are viewed a few times a year, but when needed they must be available immediately. The company wants lower storage cost than S3 Standard-IA. Which class fits BEST?

- **A.** S3 Glacier Deep Archive
- **B.** S3 Standard
- **C.** S3 Glacier Instant Retrieval
- **D.** S3 Glacier Flexible Retrieval

<details><summary>Show answer</summary>

**Answer: C**

Glacier Instant Retrieval gives millisecond access for data accessed about once a quarter, at a lower storage price than Standard-IA.

</details>

### CLF-5029 · calculation · Amazon S3 and storage classes

An object is stored in S3 Standard-IA, which has a 30-day minimum storage duration, and is deleted after 12 days. For how many days of storage is the company charged?

- **A.** 12 days
- **B.** 18 days
- **C.** 30 days
- **D.** 0 days

<details><summary>Show answer</summary>

**Answer: C**

Objects deleted before the minimum duration are charged for the full minimum: 30 days.

</details>

### CLF-5030 · scenario · Amazon S3 and storage classes

A website's bucket policy allows public read access, but visitors still receive 'Access Denied'. What is the MOST likely cause?

- **A.** Versioning is enabled
- **B.** S3 Block Public Access is still enabled for the bucket or account
- **C.** The bucket is in a different Region from the visitors
- **D.** The objects are encrypted with SSE-S3

<details><summary>Show answer</summary>

**Answer: B**

Block Public Access overrides public bucket policies. SSE-S3 doesn't block public reads.

</details>

### CLF-5042 · tricky · Glacier, EFS, FSx and Storage Gateway

A company wants Windows file shares with Active Directory authentication for its EC2 instances. A team member suggests Amazon EFS. Why is this a poor choice?

- **A.** EFS uses NFS for Linux; FSx for Windows File Server provides SMB with Active Directory
- **B.** EFS can't be encrypted
- **C.** EFS only works in a single Availability Zone
- **D.** EFS is block storage

<details><summary>Show answer</summary>

**Answer: A**

Windows SMB shares with AD integration are the job of FSx for Windows File Server.

</details>

### CLF-5043 · scenario · Glacier, EFS, FSx and Storage Gateway

Data in S3 Glacier Deep Archive is needed for an audit. The auditors can wait up to 48 hours and the company wants the lowest retrieval cost. Which retrieval option should it choose?

- **A.** Bulk retrieval
- **B.** Instant retrieval
- **C.** Expedited retrieval
- **D.** Standard retrieval

<details><summary>Show answer</summary>

**Answer: A**

Deep Archive offers Standard (within 12 hours) and Bulk (within 48 hours). Bulk is the cheapest. Expedited isn't available for Deep Archive.

</details>

### CLF-5044 · scenario · Glacier, EFS, FSx and Storage Gateway

A remote site with very limited network bandwidth must move 200 TB to AWS as quickly as possible. Which approach is MOST appropriate according to the exam?

- **A.** Use AWS DataSync over the existing link
- **B.** Use an AWS Snow Family device (Snowball) to transfer the data offline
- **C.** Use Amazon CloudFront
- **D.** Upload with the AWS Management Console

<details><summary>Show answer</summary>

**Answer: B**

For hundreds of terabytes over poor connectivity, offline transfer with a Snow Family device is the expected answer. AWS has limited Snowball for new customers since late 2025, but the exam still expects it.

</details>

### CLF-5045 · direct · Glacier, EFS, FSx and Storage Gateway

Which TWO statements correctly match each storage type to an AWS service? (Select TWO.)

- **A.** File storage – Amazon EFS
- **B.** Block storage – Amazon S3
- **C.** Object storage – Amazon EFS
- **D.** Block storage – Amazon EBS
- **E.** File storage – Amazon S3 Glacier

<details><summary>Show answer</summary>

**Answer: A, D**

Block = EBS, file = EFS (and FSx), object = S3.

</details>
