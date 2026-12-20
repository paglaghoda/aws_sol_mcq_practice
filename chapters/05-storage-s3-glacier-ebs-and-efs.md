# Chapter 5: Storage: S3, Glacier, EBS and EFS

120 questions. Click **Show answer** to check yourself.

## Easy

### C5-001 · direct · session 11

Which storage type is Amazon S3?

- **A.** Instance storage
- **B.** Block storage
- **C.** File storage
- **D.** Object storage

<details><summary>Show answer</summary>

**Answer: D**

S3 stores objects (data + metadata) identified by keys in buckets.

</details>

### C5-002 · direct · session 11

Which AWS service provides block storage volumes for EC2?

- **A.** Amazon EBS
- **B.** Amazon S3 Glacier
- **C.** Amazon EFS
- **D.** Amazon S3

<details><summary>Show answer</summary>

**Answer: A**

EBS volumes act like disks attached to EC2 instances.

</details>

### C5-003 · direct · session 11

S3 bucket names must be:

- **A.** Unique only within the account
- **B.** Numbers only
- **C.** Unique only within a Region
- **D.** Globally unique (for general purpose buckets in the global namespace)

<details><summary>Show answer</summary>

**Answer: D**

General purpose bucket names share a global namespace across all AWS accounts.

</details>

### C5-004 · direct · session 11

What durability is Amazon S3 Standard designed for?

- **A.** 99.9%
- **B.** 100%
- **C.** 99.99%
- **D.** 99.999999999% (11 nines)

<details><summary>Show answer</summary>

**Answer: D**

S3 is designed for 11 nines of durability by storing data redundantly across multiple AZs.

</details>

### C5-005 · direct · session 11

Which feature keeps multiple variants of an object so you can recover from accidental overwrites and deletes?

- **A.** S3 Transfer Acceleration
- **B.** S3 Select
- **C.** S3 Event Notifications
- **D.** S3 Versioning

<details><summary>Show answer</summary>

**Answer: D**

Versioning keeps every version of every object.

</details>

### C5-006 · direct · session 11

Which feature creates a time-limited URL to download or upload one private S3 object?

- **A.** Presigned URL
- **B.** CORS
- **C.** Block Public Access
- **D.** Bucket policy

<details><summary>Show answer</summary>

**Answer: A**

Presigned URLs carry the signer's permissions for a limited time.

</details>

### C5-007 · direct · session 11

Which server-side encryption option is applied by default to new S3 objects?

- **A.** SSE-KMS
- **B.** SSE-C
- **C.** SSE-S3
- **D.** Client-side encryption

<details><summary>Show answer</summary>

**Answer: C**

Since January 2023, S3 encrypts new objects with SSE-S3 by default.

</details>

### C5-008 · direct · session 11

Which S3 encryption option requires the customer to send the encryption key with every request?

- **A.** SSE-KMS
- **B.** SSE-S3
- **C.** DSSE-KMS
- **D.** SSE-C

<details><summary>Show answer</summary>

**Answer: D**

With SSE-C, S3 uses your key to encrypt or decrypt and doesn't store it.

</details>

### C5-009 · direct · session 11

What is required on both the source and destination buckets before S3 replication can be configured?

- **A.** Static website hosting
- **B.** Versioning
- **C.** Transfer Acceleration
- **D.** Requester Pays

<details><summary>Show answer</summary>

**Answer: B**

Cross-Region and Same-Region Replication both require versioning on both buckets.

</details>

### C5-010 · direct · session 11

Which S3 feature provides write-once-read-many (WORM) protection?

- **A.** S3 Versioning alone
- **B.** S3 Intelligent-Tiering
- **C.** S3 Inventory
- **D.** S3 Object Lock

<details><summary>Show answer</summary>

**Answer: D**

Object Lock prevents object versions from being deleted or overwritten for a retention period or under a legal hold.

</details>

### C5-011 · direct · session 11

Which TWO services can directly receive S3 event notifications? (Choose TWO.)

- **A.** Amazon EBS
- **B.** Amazon EC2 Auto Scaling
- **C.** AWS Lambda
- **D.** Amazon SQS
- **E.** AWS IAM

<details><summary>Show answer</summary>

**Answer: C, D**

S3 events can go to Lambda, SQS, SNS and EventBridge.

</details>

### C5-012 · direct · session 11

What does S3 Transfer Acceleration do?

- **A.** Moves objects to Glacier
- **B.** Speeds up long-distance uploads by routing through CloudFront edge locations
- **C.** Compresses objects
- **D.** Replicates to another Region

<details><summary>Show answer</summary>

**Answer: B**

Clients upload to the nearest edge location, and data travels to the bucket over AWS's optimised network.

</details>

### C5-013 · direct · session 11

Which S3 setting, enabled by default on new buckets, prevents bucket policies and ACLs from making data public?

- **A.** Block Public Access
- **B.** Object Lock
- **C.** Requester Pays
- **D.** Versioning

<details><summary>Show answer</summary>

**Answer: A**

Block Public Access overrides any policy or ACL that would grant public access.

</details>

### C5-014 · direct · session 11

In S3, what is an object's 'key'?

- **A.** Its encryption key
- **B.** Its version ID
- **C.** Its full name within the bucket, for example photos/2026/cake.jpg
- **D.** Its storage class

<details><summary>Show answer</summary>

**Answer: C**

The key uniquely identifies the object in the bucket. 'Folders' are just key prefixes.

</details>

### C5-040 · direct · session 12

Which S3 storage class automatically moves objects between access tiers based on changing access patterns?

- **A.** S3 One Zone-IA
- **B.** S3 Glacier Deep Archive
- **C.** S3 Intelligent-Tiering
- **D.** S3 Standard-IA

<details><summary>Show answer</summary>

**Answer: C**

Intelligent-Tiering monitors access and moves objects between tiers, with no retrieval fees.

</details>

### C5-041 · direct · session 12

Which S3 storage class is the LOWEST cost and intended for long-term archives retrieved within 12–48 hours?

- **A.** S3 Intelligent-Tiering
- **B.** S3 Glacier Deep Archive
- **C.** S3 Glacier Instant Retrieval
- **D.** S3 Standard-IA

<details><summary>Show answer</summary>

**Answer: B**

Deep Archive is the cheapest storage, with retrieval in up to 12 h (Standard) or 48 h (Bulk).

</details>

### C5-042 · direct · session 12

Which storage class stores data in only ONE Availability Zone?

- **A.** S3 Glacier Flexible Retrieval
- **B.** S3 Standard
- **C.** S3 One Zone-IA
- **D.** S3 Standard-IA

<details><summary>Show answer</summary>

**Answer: C**

One Zone-IA is cheaper but data can be lost if that AZ is destroyed.

</details>

### C5-043 · direct · session 12

What is the minimum storage duration charge for S3 Standard-IA?

- **A.** 90 days
- **B.** 180 days
- **C.** 30 days
- **D.** None

<details><summary>Show answer</summary>

**Answer: C**

Standard-IA and One Zone-IA have a 30-day minimum. Glacier Instant and Flexible have 90 days; Deep Archive has 180.

</details>

### C5-044 · direct · session 12

What is the minimum storage duration for S3 Glacier Deep Archive?

- **A.** 90 days
- **B.** 365 days
- **C.** 180 days
- **D.** 30 days

<details><summary>Show answer</summary>

**Answer: C**

Deep Archive objects are billed for at least 180 days.

</details>

### C5-045 · direct · session 12

Which Glacier Flexible Retrieval option returns data in 1–5 minutes?

- **A.** Instant
- **B.** Standard
- **C.** Expedited
- **D.** Bulk

<details><summary>Show answer</summary>

**Answer: C**

Expedited takes 1–5 minutes, Standard 3–5 hours, and Bulk 5–12 hours.

</details>

### C5-046 · direct · session 12

Which S3 storage class offers millisecond retrieval for archive data accessed about once a quarter?

- **A.** S3 Glacier Flexible Retrieval
- **B.** S3 Glacier Instant Retrieval
- **C.** S3 One Zone-IA
- **D.** S3 Glacier Deep Archive

<details><summary>Show answer</summary>

**Answer: B**

Glacier Instant Retrieval gives ms access at a lower storage price than Standard-IA.

</details>

### C5-047 · direct · session 12

Which S3 feature automatically transitions objects to cheaper storage classes or deletes them after a set time?

- **A.** Lifecycle rules
- **B.** Replication
- **C.** Object Lock
- **D.** Versioning

<details><summary>Show answer</summary>

**Answer: A**

Lifecycle configurations have transition actions and expiration actions.

</details>

### C5-048 · direct · session 12

Which AWS service provides managed SFTP, FTPS and FTP endpoints that store files in S3 or EFS?

- **A.** AWS Transfer Family
- **B.** AWS Snowball Edge
- **C.** Amazon S3 Transfer Acceleration
- **D.** AWS DataSync

<details><summary>Show answer</summary>

**Answer: A**

Transfer Family lets partners keep using SFTP while files land in S3 or EFS.

</details>

### C5-049 · direct · session 12

Which service performs online, scheduled data transfers from on-premises NFS/SMB shares to S3, EFS or FSx using an agent?

- **A.** AWS Transfer Family
- **B.** AWS Snowball Edge
- **C.** AWS DataSync
- **D.** AWS Direct Connect

<details><summary>Show answer</summary>

**Answer: C**

DataSync automates and speeds up online data movement and keeps data in sync.

</details>

### C5-050 · direct · session 12

Which option moves very large amounts of data OFFLINE using a physical device?

- **A.** AWS Transfer Family
- **B.** S3 Transfer Acceleration
- **C.** AWS Snowball Edge
- **D.** AWS DataSync

<details><summary>Show answer</summary>

**Answer: C**

Snow Family devices are shipped to you, loaded with data, and returned to AWS.

</details>

### C5-051 · direct · session 12

Which TWO lifecycle expiration actions are valid? (Choose TWO.)

- **A.** Delete noncurrent object versions after N days
- **B.** Abort incomplete multipart uploads after N days
- **C.** Convert objects to EBS snapshots
- **D.** Move objects to another AWS account
- **E.** Encrypt objects with SSE-C

<details><summary>Show answer</summary>

**Answer: A, B**

Lifecycle can expire current or noncurrent versions, clean up delete markers and abort incomplete multipart uploads.

</details>

### C5-052 · direct · session 12

Which storage class has NO retrieval fees and charges a small per-object monitoring fee?

- **A.** S3 Glacier Instant Retrieval
- **B.** S3 Intelligent-Tiering
- **C.** S3 One Zone-IA
- **D.** S3 Standard-IA

<details><summary>Show answer</summary>

**Answer: B**

Intelligent-Tiering charges a monitoring and automation fee per object but no retrieval fees.

</details>

### C5-077 · direct · session 13

Which EBS volume type is the default general purpose SSD with a 3,000 IOPS baseline regardless of size?

- **A.** st1
- **B.** gp3
- **C.** gp2
- **D.** sc1

<details><summary>Show answer</summary>

**Answer: B**

gp3 gives 3,000 IOPS and 125 MiB/s baseline at any size, and you can add more independently.

</details>

### C5-078 · direct · session 13

Which EBS volume type is designed for mission-critical databases needing the highest IOPS and sub-millisecond latency?

- **A.** gp3
- **B.** io2 Block Express
- **C.** st1
- **D.** sc1

<details><summary>Show answer</summary>

**Answer: B**

io2 Block Express supports up to 256,000 IOPS and 99.999% durability.

</details>

### C5-079 · direct · session 13

Which EBS volume types can NOT be used as boot volumes?

- **A.** io1 and io2
- **B.** st1 and sc1 (HDD)
- **C.** gp3 and gp2
- **D.** All can be boot volumes

<details><summary>Show answer</summary>

**Answer: B**

HDD-backed st1 and sc1 can't be boot volumes.

</details>

### C5-080 · direct · session 13

An EBS volume is tied to:

- **A.** A single Availability Zone
- **B.** A whole Region
- **C.** All Regions
- **D.** A placement group

<details><summary>Show answer</summary>

**Answer: A**

EBS volumes can only attach to instances in the same AZ.

</details>

### C5-081 · direct · session 13

Where are EBS snapshots stored?

- **A.** In the same EBS volume
- **B.** In AWS Outposts
- **C.** In Amazon S3 (managed by AWS)
- **D.** On the instance store

<details><summary>Show answer</summary>

**Answer: C**

Snapshots are stored durably in S3 by AWS and are incremental.

</details>

### C5-082 · direct · session 13

Which storage is physically attached to the host and loses its data when the instance stops or terminates?

- **A.** Instance store
- **B.** Amazon EBS
- **C.** Amazon S3
- **D.** Amazon EFS

<details><summary>Show answer</summary>

**Answer: A**

Instance store is ephemeral: very fast, but data is lost on stop, terminate or host failure.

</details>

### C5-083 · direct · session 13

Amazon EFS is accessed using which protocol?

- **A.** NFS (v4)
- **B.** iSCSI
- **C.** FTP
- **D.** SMB

<details><summary>Show answer</summary>

**Answer: A**

EFS is a managed NFS file system for Linux workloads.

</details>

### C5-084 · direct · session 13

What gives an EFS file system an IP address in a specific AZ inside your VPC?

- **A.** A mount target
- **B.** An internet gateway
- **C.** An Elastic IP
- **D.** A placement group

<details><summary>Show answer</summary>

**Answer: A**

Create one mount target (an ENI) per AZ. Instances mount the target in their own AZ.

</details>

### C5-085 · direct · session 13

Which service should be used for shared file storage for Windows instances using SMB?

- **A.** Amazon EBS Multi-Attach
- **B.** Amazon FSx for Windows File Server
- **C.** Amazon EFS
- **D.** S3 Standard

<details><summary>Show answer</summary>

**Answer: B**

EFS is Linux/NFS only. FSx for Windows provides SMB shares with Active Directory integration.

</details>

### C5-086 · direct · session 13

Which EFS throughput mode is recommended for spiky or unpredictable workloads and scales automatically?

- **A.** Provisioned throughput
- **B.** Bursting throughput
- **C.** Max I/O
- **D.** Elastic throughput

<details><summary>Show answer</summary>

**Answer: D**

Elastic throughput scales automatically with demand, and you pay for what you use.

</details>

### C5-087 · direct · session 13

Which TWO statements about EBS snapshots are TRUE? (Choose TWO.)

- **A.** Snapshots can be copied to other Regions
- **B.** Snapshots are incremental
- **C.** Snapshots are deleted when the instance stops
- **D.** Snapshots are stored on the instance store
- **E.** Snapshots can only be restored in the same AZ

<details><summary>Show answer</summary>

**Answer: A, B**

Snapshots store only changed blocks, can be copied across Regions, and can be restored into any AZ.

</details>

### C5-088 · direct · session 13

Which EBS feature lets a single io1/io2 volume be attached to multiple Nitro instances in the same AZ?

- **A.** Data Lifecycle Manager
- **B.** Elastic Volumes
- **C.** Fast Snapshot Restore
- **D.** Multi-Attach

<details><summary>Show answer</summary>

**Answer: D**

Multi-Attach supports up to 16 Nitro instances. The application must manage concurrent writes.

</details>

### C5-089 · direct · session 13

Which service automates the creation, retention and deletion of EBS snapshots on a schedule?

- **A.** Amazon Data Lifecycle Manager
- **B.** AWS Transfer Family
- **C.** AWS DataSync
- **D.** S3 Lifecycle

<details><summary>Show answer</summary>

**Answer: A**

Data Lifecycle Manager (or AWS Backup) automates snapshot policies.

</details>

## Medium

### C5-015 · scenario · session 11

A company must audit every use of the encryption keys protecting its S3 data, and control key rotation and access with key policies. Which encryption option should it use?

- **A.** SSE-KMS with a customer managed key
- **B.** SSE-S3
- **C.** SSE-C
- **D.** No encryption with bucket policies

<details><summary>Show answer</summary>

**Answer: A**

SSE-KMS logs key usage in CloudTrail and lets you control the key with key policies and rotation.

</details>

### C5-016 · scenario · session 11

A regulator requires financial records to be impossible to delete or overwrite by anyone, including the root user, for 7 years. What should be used?

- **A.** S3 Object Lock in Compliance mode with a 7-year retention period
- **B.** A bucket policy denying DeleteObject
- **C.** Versioning with MFA Delete
- **D.** S3 Object Lock in Governance mode

<details><summary>Show answer</summary>

**Answer: A**

Compliance mode can't be bypassed or shortened by anyone, including root. Governance mode can be overridden with special permissions.

</details>

### C5-017 · scenario · session 11

Users accidentally overwrite and delete objects in a bucket. The company wants to recover previous versions. Which TWO actions help MOST? (Choose TWO.)

- **A.** Enable Requester Pays
- **B.** Enable Transfer Acceleration
- **C.** Enable S3 Versioning
- **D.** Change the storage class to One Zone-IA
- **E.** Enable MFA Delete to protect permanent deletes

<details><summary>Show answer</summary>

**Answer: C, E**

Versioning keeps earlier versions, and MFA Delete adds protection against permanent version deletion.

</details>

### C5-018 · scenario · session 11

A company wants an HTTPS static website from S3 while keeping the bucket private. Which design is BEST?

- **A.** Enable S3 static website hosting and make the bucket public
- **B.** Use S3 Transfer Acceleration
- **C.** CloudFront distribution with Origin Access Control (OAC) to a private S3 bucket
- **D.** Use a presigned URL for every page

<details><summary>Show answer</summary>

**Answer: C**

The S3 website endpoint is HTTP only and needs public access. CloudFront with OAC serves HTTPS while the bucket stays private.

</details>

### C5-019 · tricky · session 11

A bucket policy grants public read (Principal '*', s3:GetObject), but visitors get 403 Access Denied. What is the MOST likely cause?

- **A.** The bucket name has a hyphen
- **B.** Block Public Access is still enabled on the bucket or account
- **C.** The objects are encrypted with SSE-S3
- **D.** Versioning is disabled

<details><summary>Show answer</summary>

**Answer: B**

Block Public Access overrides public policies. SSE-S3 doesn't prevent public reads.

</details>

### C5-020 · scenario · session 11

A mobile app must let users upload a photo directly to a private bucket without passing through the app server or making the bucket public. What is the simplest secure approach?

- **A.** Enable static website hosting
- **B.** Make the bucket public-write
- **C.** The backend generates a presigned PUT URL for each upload
- **D.** Embed IAM user keys in the app

<details><summary>Show answer</summary>

**Answer: C**

Presigned PUT URLs give short-lived permission for one object key.

</details>

### C5-021 · direct · session 11

A versioned bucket receives DELETE for an object without a version ID. What happens?

- **A.** All versions are permanently deleted
- **B.** The latest version moves to Glacier
- **C.** The request fails
- **D.** S3 adds a delete marker; earlier versions remain and can be restored

<details><summary>Show answer</summary>

**Answer: D**

Simple deletes in versioned buckets add a delete marker. Deleting the marker restores the object.

</details>

### C5-022 · scenario · session 11

A company needs a copy of every new object in another Region for disaster recovery. What should be configured?

- **A.** Cross-Region Replication (CRR) with versioning on both buckets
- **B.** Same-Region Replication
- **C.** S3 Transfer Acceleration
- **D.** A lifecycle rule to Glacier

<details><summary>Show answer</summary>

**Answer: A**

CRR asynchronously copies new objects to a bucket in another Region.

</details>

### C5-023 · tricky · session 11

After enabling replication on a bucket with 10 million existing objects, the team sees only new uploads arriving in the destination. Why?

- **A.** The destination must use One Zone-IA
- **B.** Replication requires Transfer Acceleration
- **C.** Replication copies only new objects by default; use S3 Batch Replication for existing ones
- **D.** Replication works only for objects under 5 GB

<details><summary>Show answer</summary>

**Answer: C**

Existing objects need Batch Replication.

</details>

### C5-024 · calculation · session 11

A bucket stores 2 TB of data, and versioning keeps on average 3 versions of each object (current + 2 older). How much storage is billed? (1 TB = 1,024 GB.)

- **A.** 4,096 GB
- **B.** 6,144 GB
- **C.** 8,192 GB
- **D.** 2,048 GB

<details><summary>Show answer</summary>

**Answer: B**

Every version is billed: 2 TB × 3 = 6 TB = 6,144 GB. Use lifecycle rules to expire noncurrent versions.

</details>

### C5-025 · scenario · session 11

Whenever an image is uploaded to S3, a thumbnail must be generated automatically. Which design requires the LEAST operational overhead?

- **A.** S3 Transfer Acceleration
- **B.** A cron job on premises
- **C.** S3 event notification that invokes a Lambda function
- **D.** An EC2 instance polling the bucket every minute

<details><summary>Show answer</summary>

**Answer: C**

Event-driven Lambda processing has no servers to manage.

</details>

### C5-026 · direct · session 11

Which statement about S3 bucket policies is TRUE?

- **A.** They can't contain conditions
- **B.** They apply to all buckets in the account
- **C.** They are resource-based JSON policies that include a Principal
- **D.** They can only be attached to IAM users

<details><summary>Show answer</summary>

**Answer: C**

Bucket policies attach to one bucket and define which principals can do what, under which conditions.

</details>

### C5-037 · direct · session 11

Which TWO are valid uses for Same-Region Replication (SRR)? (Choose TWO.)

- **A.** Aggregating logs from several buckets into one bucket
- **B.** Reducing latency for users in another continent
- **C.** Speeding up uploads from distant users
- **D.** Surviving a Region-wide outage
- **E.** Copying production data to a test account in the same Region

<details><summary>Show answer</summary>

**Answer: A, E**

SRR keeps copies in the same Region for log aggregation, prod-to-test copies or data sovereignty. Latency, Region DR and upload speed need CRR or other features.

</details>

### C5-053 · scenario · session 12

A company stores application logs that are queried often for 30 days, rarely for the next 60 days, and must be kept for 1 year but are almost never read after 90 days. Which lifecycle is MOST cost-effective?

- **A.** Deep Archive from day 0
- **B.** Keep in Standard for 1 year
- **C.** One Zone-IA forever
- **D.** Standard → Standard-IA at 30 days → Glacier Flexible or Deep Archive at 90 days → expire at 365 days

<details><summary>Show answer</summary>

**Answer: D**

Move data to cheaper tiers as access drops, then expire it when retention ends.

</details>

### C5-054 · scenario · session 12

A company has millions of objects with unpredictable access patterns and wants to optimise cost automatically without retrieval fees or lifecycle tuning. Which storage class is BEST?

- **A.** S3 One Zone-IA
- **B.** S3 Standard-IA
- **C.** S3 Glacier Flexible Retrieval
- **D.** S3 Intelligent-Tiering

<details><summary>Show answer</summary>

**Answer: D**

Intelligent-Tiering is designed for unknown or changing access patterns.

</details>

### C5-055 · scenario · session 12

Thumbnails can be regenerated from originals if lost. They're accessed infrequently but need millisecond access. Which class is MOST cost-effective?

- **A.** S3 Glacier Deep Archive
- **B.** S3 One Zone-IA
- **C.** S3 Standard
- **D.** S3 Standard-IA

<details><summary>Show answer</summary>

**Answer: B**

Re-creatable, infrequent, ms access → One Zone-IA, the cheapest IA option.

</details>

### C5-056 · scenario · session 12

Business partners send invoices using SFTP and can't change their software. The company wants files to land directly in S3 with no servers to manage. What is BEST?

- **A.** AWS DataSync agent at each partner
- **B.** An EC2 instance running an SFTP server
- **C.** Snowball Edge
- **D.** AWS Transfer Family SFTP endpoint backed by S3

<details><summary>Show answer</summary>

**Answer: D**

Transfer Family is a managed SFTP endpoint, so no servers or partner changes are needed.

</details>

### C5-057 · scenario · session 12

A company must migrate 80 TB from an on-premises NAS to Amazon EFS over a 1 Gbps link in a few days, then keep it in sync until cutover. Which service is BEST?

- **A.** S3 Transfer Acceleration
- **B.** AWS Transfer Family
- **C.** AWS Snowball Edge only
- **D.** AWS DataSync

<details><summary>Show answer</summary>

**Answer: D**

DataSync handles online NFS/SMB to EFS transfers with scheduling, verification and incremental syncs.

</details>

### C5-058 · tricky · session 12

A lifecycle rule tries to move objects from S3 Standard to Standard-IA after 7 days. What happens?

- **A.** It works and saves money
- **B.** It isn't allowed; objects must be stored at least 30 days before moving to Standard-IA or One Zone-IA
- **C.** They move to Glacier instead
- **D.** Objects are deleted

<details><summary>Show answer</summary>

**Answer: B**

Lifecycle requires objects to be at least 30 days old before moving to Standard-IA or One Zone-IA.

</details>

### C5-059 · direct · session 12

Which TWO statements about Glacier Deep Archive retrieval are TRUE? (Choose TWO.)

- **A.** Expedited retrieval is available in 1–5 minutes
- **B.** It has no minimum storage duration
- **C.** Objects can be read in milliseconds
- **D.** Bulk retrieval completes within 48 hours
- **E.** Standard retrieval completes within 12 hours

<details><summary>Show answer</summary>

**Answer: D, E**

Deep Archive offers Standard (≤12 h) and Bulk (≤48 h) only, with a 180-day minimum.

</details>

### C5-060 · calculation · session 12

1 TB of data in S3 Standard costs $0.023/GB-month. Moving it to Glacier Deep Archive costs $0.00099/GB-month. Approximately how much is saved per month? (1 TB = 1,024 GB.)

- **A.** About $2.25
- **B.** About $1.01
- **C.** About $23.55
- **D.** About $22.54

<details><summary>Show answer</summary>

**Answer: D**

Standard: 1,024 × 0.023 = $23.55. Deep Archive: 1,024 × 0.00099 = $1.01. Saving ≈ $22.54 per month.

</details>

### C5-061 · calculation · session 12

An object is stored in S3 Standard-IA and deleted after 10 days. For how many days is it billed?

- **A.** 30 days
- **B.** 10 days
- **C.** 0 days
- **D.** 90 days

<details><summary>Show answer</summary>

**Answer: A**

Standard-IA has a 30-day minimum, so deleting early still incurs a 30-day charge.

</details>

### C5-062 · scenario · session 12

A company with a fast internet connection needs to copy 500 GB once to S3 from its office, today. What is the simplest option?

- **A.** Set up Direct Connect
- **B.** Order a Snowball Edge
- **C.** Use Transfer Family
- **D.** Upload over the internet with the AWS CLI (multipart, optionally Transfer Acceleration)

<details><summary>Show answer</summary>

**Answer: D**

500 GB moves in hours over a good link. Ordering a device takes days.

</details>

### C5-075 · direct · session 12

Which TWO S3 storage classes have a 90-day minimum storage duration? (Choose TWO.)

- **A.** S3 Glacier Flexible Retrieval
- **B.** S3 Standard
- **C.** S3 Glacier Instant Retrieval
- **D.** S3 Glacier Deep Archive
- **E.** S3 Standard-IA

<details><summary>Show answer</summary>

**Answer: A, C**

Glacier Instant and Flexible are 90 days; Standard-IA is 30; Deep Archive 180; Standard has none.

</details>

### C5-076 · tricky · session 12

A question requires 'millisecond access' and 'lowest cost for data accessed once a quarter'. Which class should be eliminated FIRST?

- **A.** S3 Standard-IA
- **B.** S3 Intelligent-Tiering
- **C.** S3 Glacier Instant Retrieval
- **D.** S3 Glacier Deep Archive

<details><summary>Show answer</summary>

**Answer: D**

Deep Archive needs hours to retrieve, so it fails the millisecond requirement.

</details>

### C5-090 · scenario · session 13

Web servers in an Auto Scaling group across 3 AZs need to read and write the same set of files at the same time. Which storage should be used?

- **A.** One EBS gp3 volume
- **B.** Instance store
- **C.** EBS io2 Multi-Attach
- **D.** Amazon EFS

<details><summary>Show answer</summary>

**Answer: D**

EFS is a Regional shared file system mounted from all AZs. EBS (even Multi-Attach) is limited to one AZ.

</details>

### C5-091 · scenario · session 13

A company must encrypt an existing unencrypted EBS volume holding production data. What is the correct process?

- **A.** Encryption isn't possible for existing data
- **B.** Enable encryption on the volume in place
- **C.** Attach a KMS key to the instance
- **D.** Create a snapshot, copy it with encryption enabled, create a new volume from the encrypted copy, and swap it in

<details><summary>Show answer</summary>

**Answer: D**

Existing volumes can't be encrypted in place. Go through a snapshot copy with encryption.

</details>

### C5-092 · scenario · session 13

A cache layer needs the highest possible local disk IOPS. Data can be rebuilt if lost. Which storage is MOST suitable and cost-effective?

- **A.** Instance store volumes
- **B.** S3 Standard
- **C.** Amazon EFS
- **D.** EBS io2 Block Express

<details><summary>Show answer</summary>

**Answer: A**

Instance store gives very high IOPS at no extra charge, but is temporary. That's fine for rebuildable caches.

</details>

### C5-093 · scenario · session 13

A big data workload reads large files sequentially and needs high throughput at low cost. It doesn't boot from this volume. Which EBS type is BEST?

- **A.** io2 Block Express
- **B.** st1 (Throughput Optimized HDD)
- **C.** sc1 (Cold HDD)
- **D.** gp3

<details><summary>Show answer</summary>

**Answer: B**

st1 suits frequently accessed, throughput-heavy sequential workloads such as data warehouses and log processing.

</details>

### C5-094 · scenario · session 13

Data that is rarely accessed must be stored on EBS at the lowest possible cost. Which volume type is BEST?

- **A.** st1
- **B.** gp3
- **C.** io2
- **D.** sc1 (Cold HDD)

<details><summary>Show answer</summary>

**Answer: D**

sc1 is the lowest-cost EBS volume for infrequently accessed data.

</details>

### C5-095 · tricky · session 13

An instance in us-east-1a needs an EBS volume that currently exists in us-east-1b. What must be done?

- **A.** Enable Multi-Attach
- **B.** Change the volume's AZ setting
- **C.** Snapshot the volume and create a new volume from the snapshot in us-east-1a
- **D.** Detach and attach it directly across AZs

<details><summary>Show answer</summary>

**Answer: C**

EBS volumes can't cross AZs. Use a snapshot to create a copy in the target AZ.

</details>

### C5-096 · calculation · session 13

A gp3 volume is 200 GiB. gp3 allows up to 500 provisioned IOPS per GiB, with a maximum of 80,000. What is the maximum IOPS this volume can be provisioned with?

- **A.** 100,000
- **B.** 16,000
- **C.** 3,000
- **D.** 80,000

<details><summary>Show answer</summary>

**Answer: D**

200 × 500 = 100,000, but the volume maximum is 80,000. (160 GiB is the smallest size that can reach 80,000.)

</details>

### C5-097 · calculation · session 13

A gp2 volume gives 3 IOPS per GiB (minimum 100). What is the baseline IOPS of a 500 GiB gp2 volume, and what would the same size gp3 give at baseline?

- **A.** gp2: 1,500; gp3: 3,000
- **B.** gp2: 500; gp3: 3,000
- **C.** gp2: 3,000; gp3: 1,500
- **D.** Both: 3,000

<details><summary>Show answer</summary>

**Answer: A**

gp2 = 500 × 3 = 1,500 IOPS. gp3 has 3,000 baseline at any size, which is one reason gp3 is usually better value.

</details>

### C5-098 · scenario · session 13

A Linux application in one AZ needs a shared file system at the lowest EFS cost, and the company accepts the risk of losing data if that AZ is lost. Which option fits?

- **A.** EFS Standard (Regional)
- **B.** FSx for Windows
- **C.** EFS One Zone storage class
- **D.** EBS Multi-Attach

<details><summary>Show answer</summary>

**Answer: C**

EFS One Zone is cheaper and stores data in a single AZ.

</details>

### C5-099 · direct · session 13

Which TWO are true about EFS mount targets? (Choose TWO.)

- **A.** Mount targets are S3 buckets
- **B.** Mount targets need public IP addresses
- **C.** Their security group must allow inbound NFS (TCP 2049) from the clients
- **D.** Instances must mount a target in a different AZ
- **E.** You create at most one mount target per AZ for a file system

<details><summary>Show answer</summary>

**Answer: C, E**

One mount target per AZ, protected by a security group allowing TCP 2049 from clients.

</details>

### C5-113 · tricky · session 13

A question requires 'shared storage for hundreds of Linux instances across multiple AZs with no capacity planning'. Which option should be eliminated FIRST?

- **A.** Amazon EFS with lifecycle to IA
- **B.** Amazon EFS with Elastic throughput
- **C.** EBS io2 Multi-Attach
- **D.** Amazon EFS Standard

<details><summary>Show answer</summary>

**Answer: C**

Multi-Attach is limited to 16 instances in one AZ. All the EFS options fit.

</details>

### C5-114 · scenario · session 11

A company hosts a public static website on S3 (website endpoint) for a marketing campaign and doesn't need HTTPS. Which TWO settings are required? (Choose TWO.)

- **A.** Enable Cross-Region Replication
- **B.** Disable Block Public Access for the bucket
- **C.** Add a bucket policy allowing s3:GetObject to Principal '*'
- **D.** Enable SSE-C
- **E.** Enable S3 Object Lock

<details><summary>Show answer</summary>

**Answer: B, C**

Website endpoints serve anonymous requests, so public access must be allowed and a public-read policy added.

</details>

### C5-116 · calculation · session 12

An object is stored in Glacier Deep Archive for 100 days and then deleted. How many days are billed in total?

- **A.** 180 days
- **B.** 80 days
- **C.** 100 days
- **D.** 90 days

<details><summary>Show answer</summary>

**Answer: A**

Deep Archive has a 180-day minimum: 100 days stored + 80 days early-deletion charge = 180 days billed.

</details>

### C5-119 · scenario · session 13

An application's EBS gp3 volume is running out of space during business hours. The team wants to increase the size and IOPS with no downtime. What should they use?

- **A.** Use EFS One Zone
- **B.** Switch to instance store
- **C.** EBS Elastic Volumes (modify the volume size and IOPS while attached)
- **D.** Create a new volume and copy the data overnight

<details><summary>Show answer</summary>

**Answer: C**

Elastic Volumes lets you change size, type, IOPS and throughput on a live volume. Then extend the file system in the OS.

</details>

## Hard

### C5-027 · scenario · session 11

A bucket must reject any request not sent over HTTPS, whoever the caller is. Which bucket policy statement achieves this?

- **A.** Deny s3:GetObject when aws:SourceIp is 0.0.0.0/0
- **B.** Enable Transfer Acceleration
- **C.** Allow s3:* when aws:SecureTransport is true
- **D.** Deny s3:* on the bucket and its objects when aws:SecureTransport is false

<details><summary>Show answer</summary>

**Answer: D**

A Deny on aws:SecureTransport = false blocks HTTP for everyone. An Allow alone doesn't stop other allows that work over HTTP.

</details>

### C5-028 · scenario · session 11

An S3 bucket uses SSE-KMS. A high-traffic application starts getting throttling errors on uploads and downloads. What is the MOST likely cause and fix?

- **A.** The bucket needs Transfer Acceleration
- **B.** S3 has a limit of 100 requests per second; add more buckets
- **C.** KMS request quotas are being hit; enable S3 Bucket Keys or request a quota increase
- **D.** SSE-KMS doesn't support GetObject

<details><summary>Show answer</summary>

**Answer: C**

Each SSE-KMS operation calls KMS. S3 Bucket Keys reduce KMS calls a lot (and their cost).

</details>

### C5-029 · tricky · session 11

A company enabled Object Lock in Governance mode for 5 years. An administrator with s3:BypassGovernanceRetention deletes a locked object version. What happened?

- **A.** The deletion succeeded, because Governance mode allows bypass by users with that permission
- **B.** The deletion failed, because Object Lock can never be bypassed
- **C.** The object moved to Glacier
- **D.** The deletion succeeded only because the admin was root

<details><summary>Show answer</summary>

**Answer: A**

Governance mode allows privileged bypass. Only Compliance mode is absolute.

</details>

### C5-030 · direct · session 11

Which TWO statements about S3 objects are TRUE today? (Choose TWO.)

- **A.** Objects larger than 5 MB need Transfer Acceleration
- **B.** S3 is eventually consistent for new object reads
- **C.** A single PUT can upload at most 5 GB; larger objects need multipart upload
- **D.** An object can be up to 50 TB
- **E.** Folders are physical directories in S3

<details><summary>Show answer</summary>

**Answer: C, D**

S3 raised the object size limit to 50 TB in December 2025 (the exam still uses 5 TB). Single PUTs are capped at 5 GB, and S3 offers strong read-after-write consistency.

</details>

### C5-031 · scenario · session 11

Account A owns a bucket. Account B's application must write objects into it, and account A must own those objects automatically. Which setting BEST ensures this?

- **A.** Make the bucket public-write
- **B.** Enable Requester Pays
- **C.** Enable ACLs and ask B to add bucket-owner-full-control
- **D.** Set S3 Object Ownership to 'Bucket owner enforced' and allow account B in the bucket policy

<details><summary>Show answer</summary>

**Answer: D**

'Bucket owner enforced' disables ACLs and gives the bucket owner ownership of every object.

</details>

### C5-032 · scenario · session 11

A company needs to process 50,000 uploads per minute, and no event may be lost even if the processing service is down for 30 minutes. Which design is MOST resilient?

- **A.** S3 events invoking a single EC2 instance directly over HTTP
- **B.** S3 Transfer Acceleration
- **C.** S3 event notifications to an SQS queue, processed by consumers that scale on queue depth
- **D.** Polling the bucket list every hour

<details><summary>Show answer</summary>

**Answer: C**

SQS stores messages durably (up to 14 days), so consumers can catch up after an outage.

</details>

### C5-033 · tricky · session 11

A team wants to give a partner 7 days of download access to one object, using a presigned URL signed with temporary credentials from an IAM role session that lasts 1 hour. What happens?

- **A.** The URL stops working when the role session's credentials expire (about 1 hour)
- **B.** The URL works for the full 7 days
- **C.** The URL works only from the same VPC
- **D.** The URL never expires

<details><summary>Show answer</summary>

**Answer: A**

A presigned URL can't outlive the credentials that signed it. For longer links, sign with credentials that last long enough (up to 7 days with IAM user credentials).

</details>

### C5-034 · calculation · session 11

An app downloads 500 GB/month from S3 to the internet. S3 data transfer out costs $0.09/GB, and CloudFront transfer out costs $0.085/GB with a 60% cache hit rate (origin fetches from S3 to CloudFront are free). What is the approximate monthly transfer cost using CloudFront?

- **A.** $42.50
- **B.** $27.00
- **C.** $45.00
- **D.** $17.00

<details><summary>Show answer</summary>

**Answer: A**

All 500 GB is delivered by CloudFront: 500 × $0.085 = $42.50. S3-to-CloudFront origin transfer is free, so the cache hit rate mainly cuts origin load, not this cost.

</details>

### C5-035 · scenario · session 11

A data lake bucket receives logs from 30 accounts. Security requires that only principals from the company's AWS Organization can access it, even if a policy elsewhere is misconfigured. Which control is BEST?

- **A.** A bucket policy that denies access when aws:PrincipalOrgID isn't the company's organisation ID
- **B.** Listing all 30 account IDs in each IAM policy
- **C.** Block Public Access only
- **D.** A lifecycle rule

<details><summary>Show answer</summary>

**Answer: A**

aws:PrincipalOrgID in a Deny statement limits access to the organisation without listing every account.

</details>

### C5-036 · scenario · session 11

A company uses Same-Region Replication from prod to a test bucket but wants deletes in prod NOT to remove objects in test, while still replicating new uploads. Which is TRUE about the default behaviour?

- **A.** All deletes are always replicated
- **B.** Versioning must be disabled in test
- **C.** Replication can't be configured for test buckets
- **D.** Delete markers aren't replicated unless delete marker replication is enabled, and version-ID deletes are never replicated

<details><summary>Show answer</summary>

**Answer: D**

By default delete markers aren't replicated (it can be turned on), and permanent version deletes are never replicated, which protects the destination from malicious deletes.

</details>

### C5-038 · direct · session 11

Which TWO statements about S3 encryption options are TRUE? (Choose TWO.)

- **A.** With SSE-C, AWS doesn't store the customer's encryption key
- **B.** SSE-S3 lets you audit each key use in CloudTrail
- **C.** Client-side encryption is done by S3 after upload
- **D.** DSSE-KMS applies two independent layers of encryption
- **E.** SSE-C works over plain HTTP

<details><summary>Show answer</summary>

**Answer: A, D**

DSSE-KMS is dual-layer; SSE-C requires HTTPS and S3 discards the key. SSE-S3 has no per-request key audit, and client-side encryption happens before upload.

</details>

### C5-039 · calculation · session 11

A 30 GB video is uploaded with multipart upload in 100 MB parts (1 GB = 1,000 MB for this question). How many parts are needed, and is this within S3's 10,000-part limit?

- **A.** 3,000 parts; yes
- **B.** 30 parts; yes
- **C.** 300 parts; yes
- **D.** 30,000 parts; no

<details><summary>Show answer</summary>

**Answer: C**

30,000 MB ÷ 100 MB = 300 parts, well within 10,000. Parts can be 5 MB to 5 GB, except the last.

</details>

### C5-063 · calculation · session 12

A company must move 200 TB to S3. Its internet link is 500 Mbps and can only use 80% of it. Roughly how long would an online transfer take? (1 TB = 10^12 bytes.)

- **A.** About 5 days
- **B.** About 460 days
- **C.** About 46 days
- **D.** About 12 hours

<details><summary>Show answer</summary>

**Answer: C**

Usable = 400 Mbps = 50 MB/s. 200 × 10^12 ÷ 50 × 10^6 = 4 × 10^6 s ≈ 46 days. This is why offline transfer (Snowball) is often chosen for this much data.

</details>

### C5-064 · scenario · session 12

A research lab in a remote site with no reliable internet generates 300 TB that must reach S3 within 3 weeks. Some preprocessing must happen on site. Which option fits BEST (as the exam expects)?

- **A.** AWS Snowball Edge devices (with on-board compute)
- **B.** AWS DataSync over the internet
- **C.** S3 Transfer Acceleration
- **D.** AWS Transfer Family

<details><summary>Show answer</summary>

**Answer: A**

Offline transfer for hundreds of TB with poor connectivity, plus edge compute, is the Snowball Edge use case. (Note: AWS has limited Snowball for new customers since late 2025, but the exam expects this answer.)

</details>

### C5-065 · calculation · session 12

Objects of 100 KB each are stored in S3 Intelligent-Tiering. The monitoring fee is $0.0025 per 1,000 objects per month, but objects under 128 KB aren't monitored or charged and stay in the Frequent Access tier. For 10 million such objects, what is the monthly monitoring fee?

- **A.** $2.50
- **B.** $0
- **C.** $250
- **D.** $25

<details><summary>Show answer</summary>

**Answer: B**

Objects under 128 KB aren't monitored, so there's no fee, but they also never move to cheaper tiers. For tiny objects, Intelligent-Tiering doesn't save money.

</details>

### C5-066 · scenario · session 12

An archive must be kept 10 years and is read about twice a year. When read, data is needed within 12 hours. The company wants the lowest storage cost. Which class is BEST?

- **A.** S3 Intelligent-Tiering Frequent Access tier
- **B.** S3 Standard-IA
- **C.** S3 Glacier Instant Retrieval
- **D.** S3 Glacier Deep Archive (Standard retrieval)

<details><summary>Show answer</summary>

**Answer: D**

Deep Archive Standard retrieval is ≤12 hours, which meets the requirement at the lowest storage price.

</details>

### C5-067 · tricky · session 12

Data in Glacier Flexible Retrieval must be available within 15 minutes for an unexpected audit. Which retrieval option meets this?

- **A.** Expedited retrieval (1–5 minutes)
- **B.** Standard retrieval
- **C.** Retrieval isn't possible; use Deep Archive
- **D.** Bulk retrieval

<details><summary>Show answer</summary>

**Answer: A**

Only Expedited meets a 15-minute target. Standard takes 3–5 hours and Bulk 5–12 hours. Provisioned capacity can guarantee Expedited availability.

</details>

### C5-068 · calculation · session 12

A company stores 10 TB in Standard-IA at $0.0125/GB-month and retrieves 2 TB each month at $0.01/GB. Ignoring requests, what is the monthly cost? (1 TB = 1,024 GB.)

- **A.** About $148.48
- **B.** About $128
- **C.** About $256
- **D.** About $20.48

<details><summary>Show answer</summary>

**Answer: A**

Storage: 10,240 × 0.0125 = $128. Retrieval: 2,048 × 0.01 = $20.48. Total ≈ $148.48.

</details>

### C5-069 · scenario · session 12

An S3 bucket has versioning enabled. Costs keep rising because old versions accumulate. The company must keep old versions for 30 days for recovery, then delete them. What is the BEST lifecycle configuration?

- **A.** Disable versioning
- **B.** Expire current versions after 30 days
- **C.** Move current versions to Deep Archive
- **D.** A noncurrent version expiration rule after 30 days (optionally move noncurrent versions to IA first), plus removal of expired delete markers

<details><summary>Show answer</summary>

**Answer: D**

Noncurrent version actions target old versions only, so current data isn't touched.

</details>

### C5-070 · direct · session 12

Which TWO situations favour AWS Direct Connect over Snowball? (Choose TWO.)

- **A.** A one-time 500 TB migration from a site with no network
- **B.** Ongoing, consistent high-bandwidth transfer between on-premises and AWS
- **C.** A single 2 GB upload
- **D.** Private connectivity that doesn't go over the public internet
- **E.** Moving data from a ship at sea

<details><summary>Show answer</summary>

**Answer: B, D**

Direct Connect is a dedicated private link for continuous use. Snowball is for one-off offline bulk moves.

</details>

### C5-071 · scenario · session 12

A company wants objects moved automatically: frequently accessed data stays in Standard; anything not accessed for 30 days goes cheaper; anything not accessed for 90+ days goes to an archive tier, with no retrieval fees for the non-archive tiers. Which option meets this with the least management?

- **A.** S3 Intelligent-Tiering with the optional Archive Access tier enabled
- **B.** A lifecycle rule based on creation date
- **C.** S3 One Zone-IA
- **D.** Manual scripts with S3 Inventory

<details><summary>Show answer</summary>

**Answer: A**

Intelligent-Tiering moves objects based on actual access, not age, and can include archive tiers. Lifecycle rules are based on age, not last access.

</details>

### C5-072 · tricky · session 12

Which statement about lifecycle rules and access patterns is TRUE?

- **A.** Lifecycle transitions are based on last access time
- **B.** Lifecycle rules can't target prefixes
- **C.** Lifecycle transitions are based on object age (days since creation or becoming noncurrent), not last access
- **D.** Lifecycle rules can move objects from Glacier back to Standard

<details><summary>Show answer</summary>

**Answer: C**

To move data by access patterns, use Intelligent-Tiering. Lifecycle is age-based.

</details>

### C5-073 · calculation · session 12

An object is moved to Glacier Flexible Retrieval (90-day minimum) on day 0 and deleted on day 40. How many days of early-deletion charge apply beyond the days actually stored?

- **A.** 90 days
- **B.** 50 days
- **C.** 0 days
- **D.** 40 days

<details><summary>Show answer</summary>

**Answer: B**

You are billed for the 90-day minimum: 40 days stored + 50 days pro-rated early deletion charge.

</details>

### C5-074 · scenario · session 12

A partner sends 5 GB of files nightly via SFTP; an on-premises file server must also sync 2 TB nightly to S3; and a one-time 400 TB backup archive needs to move with a 100 Mbps link. Which combination is BEST?

- **A.** Transfer Acceleration for everything
- **B.** Snowball for everything
- **C.** Transfer Family for SFTP, DataSync for the nightly sync, Snowball for the 400 TB
- **D.** DataSync for everything

<details><summary>Show answer</summary>

**Answer: C**

Match each pattern: SFTP → Transfer Family, scheduled sync → DataSync, huge offline one-off → Snowball.

</details>

### C5-100 · scenario · session 13

An Oracle database on EC2 needs 120,000 IOPS with sub-millisecond latency and 99.999% durability on a single volume. Which volume type meets this?

- **A.** Instance store
- **B.** gp3
- **C.** io2 Block Express
- **D.** st1

<details><summary>Show answer</summary>

**Answer: C**

gp3 tops out at 80,000 IOPS. io2 Block Express reaches 256,000 IOPS with 99.999% durability. Instance store isn't durable.

</details>

### C5-101 · calculation · session 13

A team needs 12,000 IOPS on a gp3 volume of 500 GiB. Baseline is 3,000 IOPS included. Extra IOPS cost $0.005 per provisioned IOPS-month, and storage costs $0.08/GiB-month. What is the monthly cost?

- **A.** $60
- **B.** $100
- **C.** $40
- **D.** $85

<details><summary>Show answer</summary>

**Answer: D**

Storage: 500 × 0.08 = $40. Extra IOPS: (12,000 − 3,000) × 0.005 = $45. Total $85.

</details>

### C5-102 · tricky · session 13

A clustered application uses EBS Multi-Attach on io2 with a standard ext4 file system mounted on 3 instances. Data corruption occurs. What is the cause?

- **A.** Multi-Attach doesn't support io2
- **B.** Multi-Attach only works across AZs
- **C.** The instances need Elastic IPs
- **D.** ext4 isn't cluster-aware; Multi-Attach needs a cluster-aware file system or application-level coordination

<details><summary>Show answer</summary>

**Answer: D**

Multi-Attach doesn't coordinate writes. Standard file systems corrupt when several hosts write at once.

</details>

### C5-103 · scenario · session 13

Volumes restored from snapshots perform poorly at first because blocks load lazily from S3. A DR plan needs full performance immediately after restore. What should be used?

- **A.** Enable EBS Multi-Attach
- **B.** Use instance store
- **C.** Restore to sc1 volumes
- **D.** EBS Fast Snapshot Restore on the snapshot in the target AZs

<details><summary>Show answer</summary>

**Answer: D**

Fast Snapshot Restore pre-initialises volumes so they deliver full performance immediately.

</details>

### C5-104 · scenario · session 13

An EFS file system for a content management system has 1 TB, of which 80% isn't accessed after 30 days. How can storage costs be reduced automatically?

- **A.** Use Provisioned throughput
- **B.** Move the files to instance store
- **C.** Switch to Max I/O performance mode
- **D.** Enable EFS lifecycle management to move files to Infrequent Access (and Archive) after inactivity

<details><summary>Show answer</summary>

**Answer: D**

EFS lifecycle policies move files that haven't been accessed to cheaper IA/Archive classes.

</details>

### C5-105 · calculation · session 13

EFS Standard costs $0.30/GB-month and EFS IA costs $0.016/GB-month. A 1,000 GB file system moves 800 GB to IA. Ignoring access charges, what is the new monthly storage cost?

- **A.** $72.80
- **B.** $300
- **C.** $12.80
- **D.** $60

<details><summary>Show answer</summary>

**Answer: A**

Standard: 200 × 0.30 = $60. IA: 800 × 0.016 = $12.80. Total $72.80, down from $300.

</details>

### C5-106 · tricky · session 13

A developer stores session files on instance store for a web app behind an ALB. After an instance is stopped for patching, users lose sessions. Which is the BEST fix?

- **A.** Hibernate instead of stop
- **B.** Use larger instance store volumes
- **C.** Assign an Elastic IP
- **D.** Store session state in a shared durable store (for example ElastiCache or DynamoDB) instead of instance store

<details><summary>Show answer</summary>

**Answer: D**

Instance store data is lost on stop. Session state should live outside the instance.

</details>

### C5-107 · scenario · session 13

In the EFS lab, an instance hangs when running mount -t efs. The file system has a mount target in us-east-1a only, and the instance is in us-east-1b. Which TWO actions fix the issue? (Choose TWO.)

- **A.** Make sure the mount target security group allows TCP 2049 from the instance's security group
- **B.** Create a mount target in us-east-1b
- **C.** Attach an Elastic IP to the file system
- **D.** Use the SMB protocol
- **E.** Switch the file system to Max I/O mode

<details><summary>Show answer</summary>

**Answer: A, B**

Instances need a reachable mount target (ideally in their own AZ), and the SG must allow NFS 2049.

</details>

### C5-108 · direct · session 13

Which TWO statements about gp3 compared with gp2 are TRUE? (Choose TWO.)

- **A.** gp2 IOPS are independent of size
- **B.** gp3 lets you provision IOPS and throughput independently of size
- **C.** gp2 supports up to 80,000 IOPS
- **D.** gp3 baseline is 3,000 IOPS and 125 MiB/s at any size
- **E.** gp3 can be used only for data volumes

<details><summary>Show answer</summary>

**Answer: B, D**

gp3 separates performance from capacity. gp2 IOPS scale with size (3/GiB, up to 16,000).

</details>

### C5-109 · scenario · session 13

A company needs daily EBS snapshots kept for 7 days, weekly ones kept for 3 months, and a copy in another Region for DR, all without scripts. What is the BEST solution?

- **A.** S3 lifecycle rules on the snapshot bucket
- **B.** Amazon Data Lifecycle Manager (or AWS Backup) policies with schedules, retention and cross-Region copy
- **C.** Manual snapshots each day
- **D.** A cron job on an EC2 instance

<details><summary>Show answer</summary>

**Answer: B**

DLM and AWS Backup support multiple schedules, retention rules and cross-Region copy natively.

</details>

### C5-110 · tricky · session 13

An exam option suggests 'Use Amazon EFS for a Windows file share that needs SMB and Active Directory integration.' Why is this wrong?

- **A.** EFS only works in one AZ
- **B.** EFS doesn't support encryption
- **C.** EFS supports NFS for Linux only; use FSx for Windows File Server
- **D.** EFS is block storage

<details><summary>Show answer</summary>

**Answer: C**

Windows/SMB shares need Amazon FSx for Windows File Server.

</details>

### C5-111 · scenario · session 13

An accidental deletion removed an important EBS snapshot. The company wants to be able to recover deleted snapshots for 14 days in future. What should they configure?

- **A.** S3 Object Lock on the volume
- **B.** Multi-Attach
- **C.** Versioning on the EBS volume
- **D.** A Recycle Bin retention rule for EBS snapshots

<details><summary>Show answer</summary>

**Answer: D**

Recycle Bin keeps deleted snapshots (and AMIs) for a set period so they can be restored.

</details>

### C5-112 · calculation · session 13

A database needs 4 TiB of storage and 40,000 IOPS. Option A: gp3 (supports up to 80,000 IOPS). Option B: io2 Block Express. The workload doesn't need sub-millisecond latency or 99.999% durability. Which should be chosen to meet requirements at the LOWEST cost?

- **A.** io2 Block Express
- **B.** sc1
- **C.** gp3 with 40,000 provisioned IOPS
- **D.** st1

<details><summary>Show answer</summary>

**Answer: C**

gp3 now reaches 80,000 IOPS, so 40,000 fits, and gp3 is generally far cheaper per IOPS than io2. HDD volumes can't deliver this IOPS.

</details>

### C5-115 · tricky · session 11

A bucket has versioning SUSPENDED (previously enabled). A user uploads a new object with an existing key. What happens to the existing versions?

- **A.** Existing versions are kept; the new object gets version ID 'null' (replacing any previous null version)
- **B.** All versions are deleted
- **C.** Upload is rejected
- **D.** Suspension turns versioning off and removes history

<details><summary>Show answer</summary>

**Answer: A**

Suspension stops creating new version IDs but keeps existing versions. New writes use the 'null' version ID.

</details>

### C5-117 · scenario · session 12

A media company must retain raw footage for 7 years. It's read only when a legal request arrives, which allows a 2-day turnaround. Retrievals are often large (tens of TB). Which storage and retrieval choice is MOST cost-effective?

- **A.** S3 Standard-IA
- **B.** S3 Glacier Deep Archive with Bulk retrieval
- **C.** S3 Glacier Flexible Retrieval with Expedited retrieval
- **D.** S3 Glacier Instant Retrieval

<details><summary>Show answer</summary>

**Answer: B**

A 2-day window allows Deep Archive Bulk (≤48 h), the lowest storage and retrieval cost for large restores.

</details>

### C5-118 · calculation · session 12

Using a 1 Gbps link at 100% usage, how long does it take to transfer 100 TB? (1 TB = 10^12 bytes.)

- **A.** About 93 days
- **B.** About 9.3 days
- **C.** About 1 day
- **D.** About 28 hours

<details><summary>Show answer</summary>

**Answer: B**

1 Gbps = 125 MB/s. 100 × 10^12 ÷ 125 × 10^6 = 800,000 s ≈ 9.3 days. Real-world usage is lower, so plan for longer.

</details>

### C5-120 · tricky · session 13

A company deletes an EC2 instance whose root EBS volume had 'Delete on termination' enabled, and a secondary data volume with it disabled. What remains after termination?

- **A.** Only the root volume
- **B.** Neither volume
- **C.** Both volumes
- **D.** The secondary data volume (and any snapshots)

<details><summary>Show answer</summary>

**Answer: D**

Root volumes default to delete on termination, while additional volumes default to being kept. Snapshots are independent of volumes.

</details>
