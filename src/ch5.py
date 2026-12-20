from qlib import Q, chapter, session
chapter(5)

# ---------------- Session 11: storage types and S3
session(11)
Q("E","direct","Which storage type is Amazon S3?",
 ["Object storage","Block storage","File storage","Instance storage"],
 "S3 stores objects (data + metadata) identified by keys in buckets.")
Q("E","direct","Which AWS service provides block storage volumes for EC2?",
 ["Amazon EBS","Amazon S3","Amazon EFS","Amazon S3 Glacier"],
 "EBS volumes act like disks attached to EC2 instances.")
Q("E","direct","S3 bucket names must be:",
 ["Globally unique (for general purpose buckets in the global namespace)","Unique only within the account","Unique only within a Region","Numbers only"],
 "General purpose bucket names share a global namespace across all AWS accounts.")
Q("E","direct","What durability is Amazon S3 Standard designed for?",
 ["99.999999999% (11 nines)","99.9%","99.99%","100%"],
 "S3 is designed for 11 nines of durability by storing data redundantly across multiple AZs.")
Q("E","direct","Which feature keeps multiple variants of an object so you can recover from accidental overwrites and deletes?",
 ["S3 Versioning","S3 Transfer Acceleration","S3 Select","S3 Event Notifications"],
 "Versioning keeps every version of every object.")
Q("E","direct","Which feature creates a time-limited URL to download or upload one private S3 object?",
 ["Presigned URL","Bucket policy","Block Public Access","CORS"],
 "Presigned URLs carry the signer's permissions for a limited time.")
Q("E","direct","Which server-side encryption option is applied by default to new S3 objects?",
 ["SSE-S3","SSE-KMS","SSE-C","Client-side encryption"],
 "Since January 2023, S3 encrypts new objects with SSE-S3 by default.")
Q("E","direct","Which S3 encryption option requires the customer to send the encryption key with every request?",
 ["SSE-C","SSE-S3","SSE-KMS","DSSE-KMS"],
 "With SSE-C, S3 uses your key to encrypt or decrypt and doesn't store it.")
Q("E","direct","What is required on both the source and destination buckets before S3 replication can be configured?",
 ["Versioning","Transfer Acceleration","Static website hosting","Requester Pays"],
 "Cross-Region and Same-Region Replication both require versioning on both buckets.")
Q("E","direct","Which S3 feature provides write-once-read-many (WORM) protection?",
 ["S3 Object Lock","S3 Versioning alone","S3 Intelligent-Tiering","S3 Inventory"],
 "Object Lock prevents object versions from being deleted or overwritten for a retention period or under a legal hold.")
Q("E","direct","Which TWO services can directly receive S3 event notifications? (Choose TWO.)",
 ["AWS Lambda","Amazon SQS","Amazon EBS","AWS IAM","Amazon EC2 Auto Scaling"],
 "S3 events can go to Lambda, SQS, SNS and EventBridge.", k=2)
Q("E","direct","What does S3 Transfer Acceleration do?",
 ["Speeds up long-distance uploads by routing through CloudFront edge locations","Compresses objects","Moves objects to Glacier","Replicates to another Region"],
 "Clients upload to the nearest edge location, and data travels to the bucket over AWS's optimised network.")
Q("E","direct","Which S3 setting, enabled by default on new buckets, prevents bucket policies and ACLs from making data public?",
 ["Block Public Access","Object Lock","Requester Pays","Versioning"],
 "Block Public Access overrides any policy or ACL that would grant public access.")
Q("E","direct","In S3, what is an object's 'key'?",
 ["Its full name within the bucket, for example photos/2026/cake.jpg","Its encryption key","Its version ID","Its storage class"],
 "The key uniquely identifies the object in the bucket. 'Folders' are just key prefixes.")
Q("M","scenario","A company must audit every use of the encryption keys protecting its S3 data, and control key rotation and access with key policies. Which encryption option should it use?",
 ["SSE-KMS with a customer managed key","SSE-S3","SSE-C","No encryption with bucket policies"],
 "SSE-KMS logs key usage in CloudTrail and lets you control the key with key policies and rotation.")
Q("M","scenario","A regulator requires financial records to be impossible to delete or overwrite by anyone, including the root user, for 7 years. What should be used?",
 ["S3 Object Lock in Compliance mode with a 7-year retention period","S3 Object Lock in Governance mode","Versioning with MFA Delete","A bucket policy denying DeleteObject"],
 "Compliance mode can't be bypassed or shortened by anyone, including root. Governance mode can be overridden with special permissions.")
Q("M","scenario","Users accidentally overwrite and delete objects in a bucket. The company wants to recover previous versions. Which TWO actions help MOST? (Choose TWO.)",
 ["Enable S3 Versioning","Enable MFA Delete to protect permanent deletes","Enable Transfer Acceleration","Change the storage class to One Zone-IA","Enable Requester Pays"],
 "Versioning keeps earlier versions, and MFA Delete adds protection against permanent version deletion.", k=2)
Q("M","scenario","A company wants an HTTPS static website from S3 while keeping the bucket private. Which design is BEST?",
 ["CloudFront distribution with Origin Access Control (OAC) to a private S3 bucket","Enable S3 static website hosting and make the bucket public","Use a presigned URL for every page","Use S3 Transfer Acceleration"],
 "The S3 website endpoint is HTTP only and needs public access. CloudFront with OAC serves HTTPS while the bucket stays private.")
Q("M","tricky","A bucket policy grants public read (Principal '*', s3:GetObject), but visitors get 403 Access Denied. What is the MOST likely cause?",
 ["Block Public Access is still enabled on the bucket or account","Versioning is disabled","The objects are encrypted with SSE-S3","The bucket name has a hyphen"],
 "Block Public Access overrides public policies. SSE-S3 doesn't prevent public reads.")
Q("M","scenario","A mobile app must let users upload a photo directly to a private bucket without passing through the app server or making the bucket public. What is the simplest secure approach?",
 ["The backend generates a presigned PUT URL for each upload","Make the bucket public-write","Embed IAM user keys in the app","Enable static website hosting"],
 "Presigned PUT URLs give short-lived permission for one object key.")
Q("M","direct","A versioned bucket receives DELETE for an object without a version ID. What happens?",
 ["S3 adds a delete marker; earlier versions remain and can be restored","All versions are permanently deleted","The request fails","The latest version moves to Glacier"],
 "Simple deletes in versioned buckets add a delete marker. Deleting the marker restores the object.")
Q("M","scenario","A company needs a copy of every new object in another Region for disaster recovery. What should be configured?",
 ["Cross-Region Replication (CRR) with versioning on both buckets","Same-Region Replication","S3 Transfer Acceleration","A lifecycle rule to Glacier"],
 "CRR asynchronously copies new objects to a bucket in another Region.")
Q("M","tricky","After enabling replication on a bucket with 10 million existing objects, the team sees only new uploads arriving in the destination. Why?",
 ["Replication copies only new objects by default; use S3 Batch Replication for existing ones","Replication works only for objects under 5 GB","The destination must use One Zone-IA","Replication requires Transfer Acceleration"],
 "Existing objects need Batch Replication.")
Q("M","calculation","A bucket stores 2 TB of data, and versioning keeps on average 3 versions of each object (current + 2 older). How much storage is billed? (1 TB = 1,024 GB.)",
 ["6,144 GB","2,048 GB","4,096 GB","8,192 GB"],
 "Every version is billed: 2 TB × 3 = 6 TB = 6,144 GB. Use lifecycle rules to expire noncurrent versions.")
Q("M","scenario","Whenever an image is uploaded to S3, a thumbnail must be generated automatically. Which design requires the LEAST operational overhead?",
 ["S3 event notification that invokes a Lambda function","An EC2 instance polling the bucket every minute","A cron job on premises","S3 Transfer Acceleration"],
 "Event-driven Lambda processing has no servers to manage.")
Q("M","direct","Which statement about S3 bucket policies is TRUE?",
 ["They are resource-based JSON policies that include a Principal","They can only be attached to IAM users","They can't contain conditions","They apply to all buckets in the account"],
 "Bucket policies attach to one bucket and define which principals can do what, under which conditions.")
Q("H","scenario","A bucket must reject any request not sent over HTTPS, whoever the caller is. Which bucket policy statement achieves this?",
 ["Deny s3:* on the bucket and its objects when aws:SecureTransport is false","Allow s3:* when aws:SecureTransport is true","Deny s3:GetObject when aws:SourceIp is 0.0.0.0/0","Enable Transfer Acceleration"],
 "A Deny on aws:SecureTransport = false blocks HTTP for everyone. An Allow alone doesn't stop other allows that work over HTTP.")
Q("H","scenario","An S3 bucket uses SSE-KMS. A high-traffic application starts getting throttling errors on uploads and downloads. What is the MOST likely cause and fix?",
 ["KMS request quotas are being hit; enable S3 Bucket Keys or request a quota increase","S3 has a limit of 100 requests per second; add more buckets","The bucket needs Transfer Acceleration","SSE-KMS doesn't support GetObject"],
 "Each SSE-KMS operation calls KMS. S3 Bucket Keys reduce KMS calls a lot (and their cost).")
Q("H","tricky","A company enabled Object Lock in Governance mode for 5 years. An administrator with s3:BypassGovernanceRetention deletes a locked object version. What happened?",
 ["The deletion succeeded, because Governance mode allows bypass by users with that permission","The deletion failed, because Object Lock can never be bypassed","The object moved to Glacier","The deletion succeeded only because the admin was root"],
 "Governance mode allows privileged bypass. Only Compliance mode is absolute.")
Q("H","direct","Which TWO statements about S3 objects are TRUE today? (Choose TWO.)",
 ["An object can be up to 50 TB","A single PUT can upload at most 5 GB; larger objects need multipart upload","Objects larger than 5 MB need Transfer Acceleration","S3 is eventually consistent for new object reads","Folders are physical directories in S3"],
 "S3 raised the object size limit to 50 TB in December 2025 (the exam still uses 5 TB). Single PUTs are capped at 5 GB, and S3 offers strong read-after-write consistency.", k=2)
Q("H","scenario","Account A owns a bucket. Account B's application must write objects into it, and account A must own those objects automatically. Which setting BEST ensures this?",
 ["Set S3 Object Ownership to 'Bucket owner enforced' and allow account B in the bucket policy","Enable ACLs and ask B to add bucket-owner-full-control","Make the bucket public-write","Enable Requester Pays"],
 "'Bucket owner enforced' disables ACLs and gives the bucket owner ownership of every object.")
Q("H","scenario","A company needs to process 50,000 uploads per minute, and no event may be lost even if the processing service is down for 30 minutes. Which design is MOST resilient?",
 ["S3 event notifications to an SQS queue, processed by consumers that scale on queue depth","S3 events invoking a single EC2 instance directly over HTTP","Polling the bucket list every hour","S3 Transfer Acceleration"],
 "SQS stores messages durably (up to 14 days), so consumers can catch up after an outage.")
Q("H","tricky","A team wants to give a partner 7 days of download access to one object, using a presigned URL signed with temporary credentials from an IAM role session that lasts 1 hour. What happens?",
 ["The URL stops working when the role session's credentials expire (about 1 hour)","The URL works for the full 7 days","The URL never expires","The URL works only from the same VPC"],
 "A presigned URL can't outlive the credentials that signed it. For longer links, sign with credentials that last long enough (up to 7 days with IAM user credentials).")
Q("H","calculation","An app downloads 500 GB/month from S3 to the internet. S3 data transfer out costs $0.09/GB, and CloudFront transfer out costs $0.085/GB with a 60% cache hit rate (origin fetches from S3 to CloudFront are free). What is the approximate monthly transfer cost using CloudFront?",
 ["$42.50","$45.00","$17.00","$27.00"],
 "All 500 GB is delivered by CloudFront: 500 × $0.085 = $42.50. S3-to-CloudFront origin transfer is free, so the cache hit rate mainly cuts origin load, not this cost.")
Q("H","scenario","A data lake bucket receives logs from 30 accounts. Security requires that only principals from the company's AWS Organization can access it, even if a policy elsewhere is misconfigured. Which control is BEST?",
 ["A bucket policy that denies access when aws:PrincipalOrgID isn't the company's organisation ID","Listing all 30 account IDs in each IAM policy","Block Public Access only","A lifecycle rule"],
 "aws:PrincipalOrgID in a Deny statement limits access to the organisation without listing every account.")
Q("H","scenario","A company uses Same-Region Replication from prod to a test bucket but wants deletes in prod NOT to remove objects in test, while still replicating new uploads. Which is TRUE about the default behaviour?",
 ["Delete markers aren't replicated unless delete marker replication is enabled, and version-ID deletes are never replicated","All deletes are always replicated","Replication can't be configured for test buckets","Versioning must be disabled in test"],
 "By default delete markers aren't replicated (it can be turned on), and permanent version deletes are never replicated, which protects the destination from malicious deletes.")
Q("M","direct","Which TWO are valid uses for Same-Region Replication (SRR)? (Choose TWO.)",
 ["Aggregating logs from several buckets into one bucket","Copying production data to a test account in the same Region","Reducing latency for users in another continent","Surviving a Region-wide outage","Speeding up uploads from distant users"],
 "SRR keeps copies in the same Region for log aggregation, prod-to-test copies or data sovereignty. Latency, Region DR and upload speed need CRR or other features.", k=2)
Q("H","direct","Which TWO statements about S3 encryption options are TRUE? (Choose TWO.)",
 ["DSSE-KMS applies two independent layers of encryption","With SSE-C, AWS doesn't store the customer's encryption key","SSE-S3 lets you audit each key use in CloudTrail","SSE-C works over plain HTTP","Client-side encryption is done by S3 after upload"],
 "DSSE-KMS is dual-layer; SSE-C requires HTTPS and S3 discards the key. SSE-S3 has no per-request key audit, and client-side encryption happens before upload.", k=2)
Q("H","calculation","A 30 GB video is uploaded with multipart upload in 100 MB parts (1 GB = 1,000 MB for this question). How many parts are needed, and is this within S3's 10,000-part limit?",
 ["300 parts; yes","30 parts; yes","3,000 parts; yes","30,000 parts; no"],
 "30,000 MB ÷ 100 MB = 300 parts, well within 10,000. Parts can be 5 MB to 5 GB, except the last.")

# ---------------- Session 12: storage classes, lifecycle, Glacier, transfer
session(12)
Q("E","direct","Which S3 storage class automatically moves objects between access tiers based on changing access patterns?",
 ["S3 Intelligent-Tiering","S3 Standard-IA","S3 One Zone-IA","S3 Glacier Deep Archive"],
 "Intelligent-Tiering monitors access and moves objects between tiers, with no retrieval fees.")
Q("E","direct","Which S3 storage class is the LOWEST cost and intended for long-term archives retrieved within 12–48 hours?",
 ["S3 Glacier Deep Archive","S3 Glacier Instant Retrieval","S3 Standard-IA","S3 Intelligent-Tiering"],
 "Deep Archive is the cheapest storage, with retrieval in up to 12 h (Standard) or 48 h (Bulk).")
Q("E","direct","Which storage class stores data in only ONE Availability Zone?",
 ["S3 One Zone-IA","S3 Standard-IA","S3 Standard","S3 Glacier Flexible Retrieval"],
 "One Zone-IA is cheaper but data can be lost if that AZ is destroyed.")
Q("E","direct","What is the minimum storage duration charge for S3 Standard-IA?",
 ["30 days","90 days","180 days","None"],
 "Standard-IA and One Zone-IA have a 30-day minimum. Glacier Instant and Flexible have 90 days; Deep Archive has 180.")
Q("E","direct","What is the minimum storage duration for S3 Glacier Deep Archive?",
 ["180 days","30 days","90 days","365 days"],
 "Deep Archive objects are billed for at least 180 days.")
Q("E","direct","Which Glacier Flexible Retrieval option returns data in 1–5 minutes?",
 ["Expedited","Standard","Bulk","Instant"],
 "Expedited takes 1–5 minutes, Standard 3–5 hours, and Bulk 5–12 hours.")
Q("E","direct","Which S3 storage class offers millisecond retrieval for archive data accessed about once a quarter?",
 ["S3 Glacier Instant Retrieval","S3 Glacier Flexible Retrieval","S3 Glacier Deep Archive","S3 One Zone-IA"],
 "Glacier Instant Retrieval gives ms access at a lower storage price than Standard-IA.")
Q("E","direct","Which S3 feature automatically transitions objects to cheaper storage classes or deletes them after a set time?",
 ["Lifecycle rules","Versioning","Replication","Object Lock"],
 "Lifecycle configurations have transition actions and expiration actions.")
Q("E","direct","Which AWS service provides managed SFTP, FTPS and FTP endpoints that store files in S3 or EFS?",
 ["AWS Transfer Family","AWS DataSync","AWS Snowball Edge","Amazon S3 Transfer Acceleration"],
 "Transfer Family lets partners keep using SFTP while files land in S3 or EFS.")
Q("E","direct","Which service performs online, scheduled data transfers from on-premises NFS/SMB shares to S3, EFS or FSx using an agent?",
 ["AWS DataSync","AWS Transfer Family","AWS Snowball Edge","AWS Direct Connect"],
 "DataSync automates and speeds up online data movement and keeps data in sync.")
Q("E","direct","Which option moves very large amounts of data OFFLINE using a physical device?",
 ["AWS Snowball Edge","AWS DataSync","S3 Transfer Acceleration","AWS Transfer Family"],
 "Snow Family devices are shipped to you, loaded with data, and returned to AWS.")
Q("E","direct","Which TWO lifecycle expiration actions are valid? (Choose TWO.)",
 ["Delete noncurrent object versions after N days","Abort incomplete multipart uploads after N days","Convert objects to EBS snapshots","Move objects to another AWS account","Encrypt objects with SSE-C"],
 "Lifecycle can expire current or noncurrent versions, clean up delete markers and abort incomplete multipart uploads.", k=2)
Q("E","direct","Which storage class has NO retrieval fees and charges a small per-object monitoring fee?",
 ["S3 Intelligent-Tiering","S3 Standard-IA","S3 Glacier Instant Retrieval","S3 One Zone-IA"],
 "Intelligent-Tiering charges a monitoring and automation fee per object but no retrieval fees.")
Q("M","scenario","A company stores application logs that are queried often for 30 days, rarely for the next 60 days, and must be kept for 1 year but are almost never read after 90 days. Which lifecycle is MOST cost-effective?",
 ["Standard → Standard-IA at 30 days → Glacier Flexible or Deep Archive at 90 days → expire at 365 days","Keep in Standard for 1 year","Deep Archive from day 0","One Zone-IA forever"],
 "Move data to cheaper tiers as access drops, then expire it when retention ends.")
Q("M","scenario","A company has millions of objects with unpredictable access patterns and wants to optimise cost automatically without retrieval fees or lifecycle tuning. Which storage class is BEST?",
 ["S3 Intelligent-Tiering","S3 Standard-IA","S3 One Zone-IA","S3 Glacier Flexible Retrieval"],
 "Intelligent-Tiering is designed for unknown or changing access patterns.")
Q("M","scenario","Thumbnails can be regenerated from originals if lost. They're accessed infrequently but need millisecond access. Which class is MOST cost-effective?",
 ["S3 One Zone-IA","S3 Standard","S3 Glacier Deep Archive","S3 Standard-IA"],
 "Re-creatable, infrequent, ms access → One Zone-IA, the cheapest IA option.")
Q("M","scenario","Business partners send invoices using SFTP and can't change their software. The company wants files to land directly in S3 with no servers to manage. What is BEST?",
 ["AWS Transfer Family SFTP endpoint backed by S3","An EC2 instance running an SFTP server","AWS DataSync agent at each partner","Snowball Edge"],
 "Transfer Family is a managed SFTP endpoint, so no servers or partner changes are needed.")
Q("M","scenario","A company must migrate 80 TB from an on-premises NAS to Amazon EFS over a 1 Gbps link in a few days, then keep it in sync until cutover. Which service is BEST?",
 ["AWS DataSync","AWS Transfer Family","S3 Transfer Acceleration","AWS Snowball Edge only"],
 "DataSync handles online NFS/SMB to EFS transfers with scheduling, verification and incremental syncs.")
Q("M","tricky","A lifecycle rule tries to move objects from S3 Standard to Standard-IA after 7 days. What happens?",
 ["It isn't allowed; objects must be stored at least 30 days before moving to Standard-IA or One Zone-IA","It works and saves money","Objects are deleted","They move to Glacier instead"],
 "Lifecycle requires objects to be at least 30 days old before moving to Standard-IA or One Zone-IA.")
Q("M","direct","Which TWO statements about Glacier Deep Archive retrieval are TRUE? (Choose TWO.)",
 ["Standard retrieval completes within 12 hours","Bulk retrieval completes within 48 hours","Expedited retrieval is available in 1–5 minutes","Objects can be read in milliseconds","It has no minimum storage duration"],
 "Deep Archive offers Standard (≤12 h) and Bulk (≤48 h) only, with a 180-day minimum.", k=2)
Q("M","calculation","1 TB of data in S3 Standard costs $0.023/GB-month. Moving it to Glacier Deep Archive costs $0.00099/GB-month. Approximately how much is saved per month? (1 TB = 1,024 GB.)",
 ["About $22.54","About $23.55","About $1.01","About $2.25"],
 "Standard: 1,024 × 0.023 = $23.55. Deep Archive: 1,024 × 0.00099 = $1.01. Saving ≈ $22.54 per month.")
Q("M","calculation","An object is stored in S3 Standard-IA and deleted after 10 days. For how many days is it billed?",
 ["30 days","10 days","0 days","90 days"],
 "Standard-IA has a 30-day minimum, so deleting early still incurs a 30-day charge.")
Q("M","scenario","A company with a fast internet connection needs to copy 500 GB once to S3 from its office, today. What is the simplest option?",
 ["Upload over the internet with the AWS CLI (multipart, optionally Transfer Acceleration)","Order a Snowball Edge","Set up Direct Connect","Use Transfer Family"],
 "500 GB moves in hours over a good link. Ordering a device takes days.")
Q("H","calculation","A company must move 200 TB to S3. Its internet link is 500 Mbps and can only use 80% of it. Roughly how long would an online transfer take? (1 TB = 10^12 bytes.)",
 ["About 46 days","About 5 days","About 12 hours","About 460 days"],
 "Usable = 400 Mbps = 50 MB/s. 200 × 10^12 ÷ 50 × 10^6 = 4 × 10^6 s ≈ 46 days. This is why offline transfer (Snowball) is often chosen for this much data.")
Q("H","scenario","A research lab in a remote site with no reliable internet generates 300 TB that must reach S3 within 3 weeks. Some preprocessing must happen on site. Which option fits BEST (as the exam expects)?",
 ["AWS Snowball Edge devices (with on-board compute)","AWS DataSync over the internet","AWS Transfer Family","S3 Transfer Acceleration"],
 "Offline transfer for hundreds of TB with poor connectivity, plus edge compute, is the Snowball Edge use case. (Note: AWS has limited Snowball for new customers since late 2025, but the exam expects this answer.)")
Q("H","calculation","Objects of 100 KB each are stored in S3 Intelligent-Tiering. The monitoring fee is $0.0025 per 1,000 objects per month, but objects under 128 KB aren't monitored or charged and stay in the Frequent Access tier. For 10 million such objects, what is the monthly monitoring fee?",
 ["$0","$25","$2.50","$250"],
 "Objects under 128 KB aren't monitored, so there's no fee, but they also never move to cheaper tiers. For tiny objects, Intelligent-Tiering doesn't save money.")
Q("H","scenario","An archive must be kept 10 years and is read about twice a year. When read, data is needed within 12 hours. The company wants the lowest storage cost. Which class is BEST?",
 ["S3 Glacier Deep Archive (Standard retrieval)","S3 Glacier Instant Retrieval","S3 Standard-IA","S3 Intelligent-Tiering Frequent Access tier"],
 "Deep Archive Standard retrieval is ≤12 hours, which meets the requirement at the lowest storage price.")
Q("H","tricky","Data in Glacier Flexible Retrieval must be available within 15 minutes for an unexpected audit. Which retrieval option meets this?",
 ["Expedited retrieval (1–5 minutes)","Standard retrieval","Bulk retrieval","Retrieval isn't possible; use Deep Archive"],
 "Only Expedited meets a 15-minute target. Standard takes 3–5 hours and Bulk 5–12 hours. Provisioned capacity can guarantee Expedited availability.")
Q("H","calculation","A company stores 10 TB in Standard-IA at $0.0125/GB-month and retrieves 2 TB each month at $0.01/GB. Ignoring requests, what is the monthly cost? (1 TB = 1,024 GB.)",
 ["About $148.48","About $128","About $20.48","About $256"],
 "Storage: 10,240 × 0.0125 = $128. Retrieval: 2,048 × 0.01 = $20.48. Total ≈ $148.48.")
Q("H","scenario","An S3 bucket has versioning enabled. Costs keep rising because old versions accumulate. The company must keep old versions for 30 days for recovery, then delete them. What is the BEST lifecycle configuration?",
 ["A noncurrent version expiration rule after 30 days (optionally move noncurrent versions to IA first), plus removal of expired delete markers","Disable versioning","Expire current versions after 30 days","Move current versions to Deep Archive"],
 "Noncurrent version actions target old versions only, so current data isn't touched.")
Q("H","direct","Which TWO situations favour AWS Direct Connect over Snowball? (Choose TWO.)",
 ["Ongoing, consistent high-bandwidth transfer between on-premises and AWS","Private connectivity that doesn't go over the public internet","A one-time 500 TB migration from a site with no network","Moving data from a ship at sea","A single 2 GB upload"],
 "Direct Connect is a dedicated private link for continuous use. Snowball is for one-off offline bulk moves.", k=2)
Q("H","scenario","A company wants objects moved automatically: frequently accessed data stays in Standard; anything not accessed for 30 days goes cheaper; anything not accessed for 90+ days goes to an archive tier, with no retrieval fees for the non-archive tiers. Which option meets this with the least management?",
 ["S3 Intelligent-Tiering with the optional Archive Access tier enabled","A lifecycle rule based on creation date","Manual scripts with S3 Inventory","S3 One Zone-IA"],
 "Intelligent-Tiering moves objects based on actual access, not age, and can include archive tiers. Lifecycle rules are based on age, not last access.")
Q("H","tricky","Which statement about lifecycle rules and access patterns is TRUE?",
 ["Lifecycle transitions are based on object age (days since creation or becoming noncurrent), not last access","Lifecycle transitions are based on last access time","Lifecycle rules can move objects from Glacier back to Standard","Lifecycle rules can't target prefixes"],
 "To move data by access patterns, use Intelligent-Tiering. Lifecycle is age-based.")
Q("H","calculation","An object is moved to Glacier Flexible Retrieval (90-day minimum) on day 0 and deleted on day 40. How many days of early-deletion charge apply beyond the days actually stored?",
 ["50 days","40 days","90 days","0 days"],
 "You are billed for the 90-day minimum: 40 days stored + 50 days pro-rated early deletion charge.")
Q("H","scenario","A partner sends 5 GB of files nightly via SFTP; an on-premises file server must also sync 2 TB nightly to S3; and a one-time 400 TB backup archive needs to move with a 100 Mbps link. Which combination is BEST?",
 ["Transfer Family for SFTP, DataSync for the nightly sync, Snowball for the 400 TB","DataSync for everything","Snowball for everything","Transfer Acceleration for everything"],
 "Match each pattern: SFTP → Transfer Family, scheduled sync → DataSync, huge offline one-off → Snowball.")
Q("M","direct","Which TWO S3 storage classes have a 90-day minimum storage duration? (Choose TWO.)",
 ["S3 Glacier Instant Retrieval","S3 Glacier Flexible Retrieval","S3 Standard-IA","S3 Glacier Deep Archive","S3 Standard"],
 "Glacier Instant and Flexible are 90 days; Standard-IA is 30; Deep Archive 180; Standard has none.", k=2)
Q("M","tricky","A question requires 'millisecond access' and 'lowest cost for data accessed once a quarter'. Which class should be eliminated FIRST?",
 ["S3 Glacier Deep Archive","S3 Glacier Instant Retrieval","S3 Standard-IA","S3 Intelligent-Tiering"],
 "Deep Archive needs hours to retrieve, so it fails the millisecond requirement.")

# ---------------- Session 13: EBS, instance store, EFS
session(13)
Q("E","direct","Which EBS volume type is the default general purpose SSD with a 3,000 IOPS baseline regardless of size?",
 ["gp3","gp2","st1","sc1"],
 "gp3 gives 3,000 IOPS and 125 MiB/s baseline at any size, and you can add more independently.")
Q("E","direct","Which EBS volume type is designed for mission-critical databases needing the highest IOPS and sub-millisecond latency?",
 ["io2 Block Express","gp3","st1","sc1"],
 "io2 Block Express supports up to 256,000 IOPS and 99.999% durability.")
Q("E","direct","Which EBS volume types can NOT be used as boot volumes?",
 ["st1 and sc1 (HDD)","gp3 and gp2","io1 and io2","All can be boot volumes"],
 "HDD-backed st1 and sc1 can't be boot volumes.")
Q("E","direct","An EBS volume is tied to:",
 ["A single Availability Zone","A whole Region","All Regions","A placement group"],
 "EBS volumes can only attach to instances in the same AZ.")
Q("E","direct","Where are EBS snapshots stored?",
 ["In Amazon S3 (managed by AWS)","On the instance store","In the same EBS volume","In AWS Outposts"],
 "Snapshots are stored durably in S3 by AWS and are incremental.")
Q("E","direct","Which storage is physically attached to the host and loses its data when the instance stops or terminates?",
 ["Instance store","Amazon EBS","Amazon EFS","Amazon S3"],
 "Instance store is ephemeral: very fast, but data is lost on stop, terminate or host failure.")
Q("E","direct","Amazon EFS is accessed using which protocol?",
 ["NFS (v4)","SMB","iSCSI","FTP"],
 "EFS is a managed NFS file system for Linux workloads.")
Q("E","direct","What gives an EFS file system an IP address in a specific AZ inside your VPC?",
 ["A mount target","An Elastic IP","An internet gateway","A placement group"],
 "Create one mount target (an ENI) per AZ. Instances mount the target in their own AZ.")
Q("E","direct","Which service should be used for shared file storage for Windows instances using SMB?",
 ["Amazon FSx for Windows File Server","Amazon EFS","Amazon EBS Multi-Attach","S3 Standard"],
 "EFS is Linux/NFS only. FSx for Windows provides SMB shares with Active Directory integration.")
Q("E","direct","Which EFS throughput mode is recommended for spiky or unpredictable workloads and scales automatically?",
 ["Elastic throughput","Provisioned throughput","Bursting throughput","Max I/O"],
 "Elastic throughput scales automatically with demand, and you pay for what you use.")
Q("E","direct","Which TWO statements about EBS snapshots are TRUE? (Choose TWO.)",
 ["Snapshots are incremental","Snapshots can be copied to other Regions","Snapshots are stored on the instance store","Snapshots are deleted when the instance stops","Snapshots can only be restored in the same AZ"],
 "Snapshots store only changed blocks, can be copied across Regions, and can be restored into any AZ.", k=2)
Q("E","direct","Which EBS feature lets a single io1/io2 volume be attached to multiple Nitro instances in the same AZ?",
 ["Multi-Attach","Fast Snapshot Restore","Elastic Volumes","Data Lifecycle Manager"],
 "Multi-Attach supports up to 16 Nitro instances. The application must manage concurrent writes.")
Q("E","direct","Which service automates the creation, retention and deletion of EBS snapshots on a schedule?",
 ["Amazon Data Lifecycle Manager","AWS DataSync","S3 Lifecycle","AWS Transfer Family"],
 "Data Lifecycle Manager (or AWS Backup) automates snapshot policies.")
Q("M","scenario","Web servers in an Auto Scaling group across 3 AZs need to read and write the same set of files at the same time. Which storage should be used?",
 ["Amazon EFS","One EBS gp3 volume","Instance store","EBS io2 Multi-Attach"],
 "EFS is a Regional shared file system mounted from all AZs. EBS (even Multi-Attach) is limited to one AZ.")
Q("M","scenario","A company must encrypt an existing unencrypted EBS volume holding production data. What is the correct process?",
 ["Create a snapshot, copy it with encryption enabled, create a new volume from the encrypted copy, and swap it in","Enable encryption on the volume in place","Attach a KMS key to the instance","Encryption isn't possible for existing data"],
 "Existing volumes can't be encrypted in place. Go through a snapshot copy with encryption.")
Q("M","scenario","A cache layer needs the highest possible local disk IOPS. Data can be rebuilt if lost. Which storage is MOST suitable and cost-effective?",
 ["Instance store volumes","EBS io2 Block Express","Amazon EFS","S3 Standard"],
 "Instance store gives very high IOPS at no extra charge, but is temporary. That's fine for rebuildable caches.")
Q("M","scenario","A big data workload reads large files sequentially and needs high throughput at low cost. It doesn't boot from this volume. Which EBS type is BEST?",
 ["st1 (Throughput Optimized HDD)","sc1 (Cold HDD)","io2 Block Express","gp3"],
 "st1 suits frequently accessed, throughput-heavy sequential workloads such as data warehouses and log processing.")
Q("M","scenario","Data that is rarely accessed must be stored on EBS at the lowest possible cost. Which volume type is BEST?",
 ["sc1 (Cold HDD)","st1","gp3","io2"],
 "sc1 is the lowest-cost EBS volume for infrequently accessed data.")
Q("M","tricky","An instance in us-east-1a needs an EBS volume that currently exists in us-east-1b. What must be done?",
 ["Snapshot the volume and create a new volume from the snapshot in us-east-1a","Detach and attach it directly across AZs","Enable Multi-Attach","Change the volume's AZ setting"],
 "EBS volumes can't cross AZs. Use a snapshot to create a copy in the target AZ.")
Q("M","calculation","A gp3 volume is 200 GiB. gp3 allows up to 500 provisioned IOPS per GiB, with a maximum of 80,000. What is the maximum IOPS this volume can be provisioned with?",
 ["80,000","100,000","3,000","16,000"],
 "200 × 500 = 100,000, but the volume maximum is 80,000. (160 GiB is the smallest size that can reach 80,000.)")
Q("M","calculation","A gp2 volume gives 3 IOPS per GiB (minimum 100). What is the baseline IOPS of a 500 GiB gp2 volume, and what would the same size gp3 give at baseline?",
 ["gp2: 1,500; gp3: 3,000","gp2: 3,000; gp3: 1,500","gp2: 500; gp3: 3,000","Both: 3,000"],
 "gp2 = 500 × 3 = 1,500 IOPS. gp3 has 3,000 baseline at any size, which is one reason gp3 is usually better value.")
Q("M","scenario","A Linux application in one AZ needs a shared file system at the lowest EFS cost, and the company accepts the risk of losing data if that AZ is lost. Which option fits?",
 ["EFS One Zone storage class","EFS Standard (Regional)","FSx for Windows","EBS Multi-Attach"],
 "EFS One Zone is cheaper and stores data in a single AZ.")
Q("M","direct","Which TWO are true about EFS mount targets? (Choose TWO.)",
 ["Their security group must allow inbound NFS (TCP 2049) from the clients","You create at most one mount target per AZ for a file system","Mount targets need public IP addresses","Instances must mount a target in a different AZ","Mount targets are S3 buckets"],
 "One mount target per AZ, protected by a security group allowing TCP 2049 from clients.", k=2)
Q("H","scenario","An Oracle database on EC2 needs 120,000 IOPS with sub-millisecond latency and 99.999% durability on a single volume. Which volume type meets this?",
 ["io2 Block Express","gp3","st1","Instance store"],
 "gp3 tops out at 80,000 IOPS. io2 Block Express reaches 256,000 IOPS with 99.999% durability. Instance store isn't durable.")
Q("H","calculation","A team needs 12,000 IOPS on a gp3 volume of 500 GiB. Baseline is 3,000 IOPS included. Extra IOPS cost $0.005 per provisioned IOPS-month, and storage costs $0.08/GiB-month. What is the monthly cost?",
 ["$85","$40","$60","$100"],
 "Storage: 500 × 0.08 = $40. Extra IOPS: (12,000 − 3,000) × 0.005 = $45. Total $85.")
Q("H","tricky","A clustered application uses EBS Multi-Attach on io2 with a standard ext4 file system mounted on 3 instances. Data corruption occurs. What is the cause?",
 ["ext4 isn't cluster-aware; Multi-Attach needs a cluster-aware file system or application-level coordination","Multi-Attach doesn't support io2","Multi-Attach only works across AZs","The instances need Elastic IPs"],
 "Multi-Attach doesn't coordinate writes. Standard file systems corrupt when several hosts write at once.")
Q("H","scenario","Volumes restored from snapshots perform poorly at first because blocks load lazily from S3. A DR plan needs full performance immediately after restore. What should be used?",
 ["EBS Fast Snapshot Restore on the snapshot in the target AZs","Restore to sc1 volumes","Use instance store","Enable EBS Multi-Attach"],
 "Fast Snapshot Restore pre-initialises volumes so they deliver full performance immediately.")
Q("H","scenario","An EFS file system for a content management system has 1 TB, of which 80% isn't accessed after 30 days. How can storage costs be reduced automatically?",
 ["Enable EFS lifecycle management to move files to Infrequent Access (and Archive) after inactivity","Switch to Max I/O performance mode","Use Provisioned throughput","Move the files to instance store"],
 "EFS lifecycle policies move files that haven't been accessed to cheaper IA/Archive classes.")
Q("H","calculation","EFS Standard costs $0.30/GB-month and EFS IA costs $0.016/GB-month. A 1,000 GB file system moves 800 GB to IA. Ignoring access charges, what is the new monthly storage cost?",
 ["$72.80","$300","$60","$12.80"],
 "Standard: 200 × 0.30 = $60. IA: 800 × 0.016 = $12.80. Total $72.80, down from $300.")
Q("H","tricky","A developer stores session files on instance store for a web app behind an ALB. After an instance is stopped for patching, users lose sessions. Which is the BEST fix?",
 ["Store session state in a shared durable store (for example ElastiCache or DynamoDB) instead of instance store","Use larger instance store volumes","Hibernate instead of stop","Assign an Elastic IP"],
 "Instance store data is lost on stop. Session state should live outside the instance.")
Q("H","scenario","In the EFS lab, an instance hangs when running mount -t efs. The file system has a mount target in us-east-1a only, and the instance is in us-east-1b. Which TWO actions fix the issue? (Choose TWO.)",
 ["Create a mount target in us-east-1b","Make sure the mount target security group allows TCP 2049 from the instance's security group","Attach an Elastic IP to the file system","Switch the file system to Max I/O mode","Use the SMB protocol"],
 "Instances need a reachable mount target (ideally in their own AZ), and the SG must allow NFS 2049.", k=2)
Q("H","direct","Which TWO statements about gp3 compared with gp2 are TRUE? (Choose TWO.)",
 ["gp3 lets you provision IOPS and throughput independently of size","gp3 baseline is 3,000 IOPS and 125 MiB/s at any size","gp2 IOPS are independent of size","gp3 can be used only for data volumes","gp2 supports up to 80,000 IOPS"],
 "gp3 separates performance from capacity. gp2 IOPS scale with size (3/GiB, up to 16,000).", k=2)
Q("H","scenario","A company needs daily EBS snapshots kept for 7 days, weekly ones kept for 3 months, and a copy in another Region for DR, all without scripts. What is the BEST solution?",
 ["Amazon Data Lifecycle Manager (or AWS Backup) policies with schedules, retention and cross-Region copy","A cron job on an EC2 instance","S3 lifecycle rules on the snapshot bucket","Manual snapshots each day"],
 "DLM and AWS Backup support multiple schedules, retention rules and cross-Region copy natively.")
Q("H","tricky","An exam option suggests 'Use Amazon EFS for a Windows file share that needs SMB and Active Directory integration.' Why is this wrong?",
 ["EFS supports NFS for Linux only; use FSx for Windows File Server","EFS is block storage","EFS only works in one AZ","EFS doesn't support encryption"],
 "Windows/SMB shares need Amazon FSx for Windows File Server.")
Q("H","scenario","An accidental deletion removed an important EBS snapshot. The company wants to be able to recover deleted snapshots for 14 days in future. What should they configure?",
 ["A Recycle Bin retention rule for EBS snapshots","Versioning on the EBS volume","S3 Object Lock on the volume","Multi-Attach"],
 "Recycle Bin keeps deleted snapshots (and AMIs) for a set period so they can be restored.")
Q("H","calculation","A database needs 4 TiB of storage and 40,000 IOPS. Option A: gp3 (supports up to 80,000 IOPS). Option B: io2 Block Express. The workload doesn't need sub-millisecond latency or 99.999% durability. Which should be chosen to meet requirements at the LOWEST cost?",
 ["gp3 with 40,000 provisioned IOPS","io2 Block Express","st1","sc1"],
 "gp3 now reaches 80,000 IOPS, so 40,000 fits, and gp3 is generally far cheaper per IOPS than io2. HDD volumes can't deliver this IOPS.")
Q("M","tricky","A question requires 'shared storage for hundreds of Linux instances across multiple AZs with no capacity planning'. Which option should be eliminated FIRST?",
 ["EBS io2 Multi-Attach","Amazon EFS Standard","Amazon EFS with Elastic throughput","Amazon EFS with lifecycle to IA"],
 "Multi-Attach is limited to 16 instances in one AZ. All the EFS options fit.")

# ---------------- extra mix (sessions 11-13)
session(11)
Q("M","scenario","A company hosts a public static website on S3 (website endpoint) for a marketing campaign and doesn't need HTTPS. Which TWO settings are required? (Choose TWO.)",
 ["Disable Block Public Access for the bucket","Add a bucket policy allowing s3:GetObject to Principal '*'","Enable S3 Object Lock","Enable SSE-C","Enable Cross-Region Replication"],
 "Website endpoints serve anonymous requests, so public access must be allowed and a public-read policy added.", k=2)
Q("H","tricky","A bucket has versioning SUSPENDED (previously enabled). A user uploads a new object with an existing key. What happens to the existing versions?",
 ["Existing versions are kept; the new object gets version ID 'null' (replacing any previous null version)","All versions are deleted","Upload is rejected","Suspension turns versioning off and removes history"],
 "Suspension stops creating new version IDs but keeps existing versions. New writes use the 'null' version ID.")
session(12)
Q("M","calculation","An object is stored in Glacier Deep Archive for 100 days and then deleted. How many days are billed in total?",
 ["180 days","100 days","90 days","80 days"],
 "Deep Archive has a 180-day minimum: 100 days stored + 80 days early-deletion charge = 180 days billed.")
Q("H","scenario","A media company must retain raw footage for 7 years. It's read only when a legal request arrives, which allows a 2-day turnaround. Retrievals are often large (tens of TB). Which storage and retrieval choice is MOST cost-effective?",
 ["S3 Glacier Deep Archive with Bulk retrieval","S3 Glacier Instant Retrieval","S3 Standard-IA","S3 Glacier Flexible Retrieval with Expedited retrieval"],
 "A 2-day window allows Deep Archive Bulk (≤48 h), the lowest storage and retrieval cost for large restores.")
Q("H","calculation","Using a 1 Gbps link at 100% usage, how long does it take to transfer 100 TB? (1 TB = 10^12 bytes.)",
 ["About 9.3 days","About 1 day","About 28 hours","About 93 days"],
 "1 Gbps = 125 MB/s. 100 × 10^12 ÷ 125 × 10^6 = 800,000 s ≈ 9.3 days. Real-world usage is lower, so plan for longer.")
session(13)
Q("M","scenario","An application's EBS gp3 volume is running out of space during business hours. The team wants to increase the size and IOPS with no downtime. What should they use?",
 ["EBS Elastic Volumes (modify the volume size and IOPS while attached)","Create a new volume and copy the data overnight","Switch to instance store","Use EFS One Zone"],
 "Elastic Volumes lets you change size, type, IOPS and throughput on a live volume. Then extend the file system in the OS.")
Q("H","tricky","A company deletes an EC2 instance whose root EBS volume had 'Delete on termination' enabled, and a secondary data volume with it disabled. What remains after termination?",
 ["The secondary data volume (and any snapshots)","Both volumes","Neither volume","Only the root volume"],
 "Root volumes default to delete on termination, while additional volumes default to being kept. Snapshots are independent of volumes.")
