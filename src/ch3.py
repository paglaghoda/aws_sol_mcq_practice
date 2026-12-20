from qlib import Q, chapter, session
chapter(3)

# ---------------- Session 5: users, groups, policies
session(5)
Q("E","direct","Is AWS IAM a Regional or global service?",
 ["Global","Regional","Per Availability Zone","Per VPC"],
 "IAM users, groups, roles and policies are global and apply across all Regions.")
Q("E","direct","What can an IAM group contain?",
 ["IAM users only","Users and other groups","Users and roles","Roles only"],
 "Groups hold users only. Groups can't be nested and roles can't be members.")
Q("E","direct","Which policy element states whether a statement allows or denies access?",
 ["Effect","Action","Resource","Principal"],
 "Effect is either Allow or Deny.")
Q("E","direct","Which policy element lists API operations such as s3:GetObject?",
 ["Action","Effect","Resource","Condition"],
 "The Action element names the service actions the statement covers.")
Q("E","direct","Which policy element is used to restrict access to requests from a specific IP range?",
 ["Condition","Action","Effect","Version"],
 "Conditions such as aws:SourceIp add extra rules for when a statement applies.")
Q("E","direct","Which type of policy includes a Principal element?",
 ["Resource-based policy (for example an S3 bucket policy)","Identity-based policy attached to a user","AWS managed policy attached to a group","Permissions boundary"],
 "Resource-based policies name WHO gets access (the Principal). Identity-based policies apply to the identity they're attached to.")
Q("E","direct","Which policy type is deleted automatically when the identity it is attached to is deleted?",
 ["Inline policy","AWS managed policy","Customer managed policy","Service control policy"],
 "Inline policies are embedded in a single identity and share its lifecycle.")
Q("E","direct","Which credential type does an IAM user use to sign in to the AWS Management Console?",
 ["Username and password (plus MFA if configured)","Access key ID and secret access key","An SSH key pair","An X.509 certificate only"],
 "Console sign-in uses a password. Access keys are for programmatic access (CLI/SDK).")
Q("E","direct","Which TWO are valid MFA device types for IAM users? (Choose TWO.)",
 ["Virtual authenticator app","FIDO security key (passkey)","SMS to any landline","A second password","An Elastic IP address"],
 "IAM supports virtual MFA apps, FIDO security keys / passkeys and hardware TOTP tokens.", k=2)
Q("E","direct","Which IAM feature enforces minimum length and complexity for IAM user passwords?",
 ["Account password policy","Service control policy","Permissions boundary","Access Analyzer"],
 "The account password policy sets length, complexity, expiry and reuse rules for IAM users.")
Q("E","direct","Who maintains and updates AWS managed policies?",
 ["AWS","The customer","AWS Support on request","AWS Organizations"],
 "AWS creates and updates AWS managed policies. You can attach them but can't edit them.")
Q("E","direct","What is the 'Version' value used in current IAM policy documents?",
 ["2012-10-17","2008-10-17","2023-01-01","v1"],
 "\"2012-10-17\" is the current policy language version and should always be used.")
Q("E","direct","What is the BEST way to give 20 developers the same permissions?",
 ["Create a group, attach the policy to the group, and add the developers","Attach an inline policy to each user","Share one IAM user among the developers","Use the root account"],
 "Groups make permission management simple and consistent for many users.")
Q("M","calculation","A customer managed policy is edited six times after creation. How many versions can IAM keep at most, and what must happen before a new edit when the limit is reached?",
 ["5 versions; delete a non-default version first","10 versions; nothing","Unlimited versions","1 version; edits overwrite"],
 "Customer managed policies keep up to 5 versions. At the limit you must delete an old non-default version before saving a new one.")
Q("M","tricky","A policy allows s3:ListBucket on arn:aws:s3:::reports/*. Users get Access Denied when listing the bucket. Why?",
 ["ListBucket applies to the bucket ARN arn:aws:s3:::reports, not the objects ARN","ListBucket requires a Condition","The Effect must be Deny","S3 actions can't be used in IAM policies"],
 "Bucket-level actions (ListBucket) need the bucket ARN. Object-level actions (GetObject) need bucket/*.")
Q("M","scenario","Several teams need the same custom permission set, and the security team wants to roll back if a change breaks something. Which policy type is BEST?",
 ["Customer managed policy","Inline policy on each user","AWS managed policy","Bucket ACL"],
 "Customer managed policies are reusable across identities and versioned, so you can roll back to a previous default version.")
Q("M","scenario","A contractor's IAM user must have a permission that must never be reused or attached to anyone else, and must disappear when the user is deleted. Which option fits?",
 ["Inline policy on the contractor's user","Customer managed policy","AWS managed policy","Group policy"],
 "Inline policies keep a strict one-to-one relationship and are deleted with the identity.")
Q("M","tricky","Can an IAM group be specified as the Principal in an S3 bucket policy?",
 ["No, groups aren't principals; use users, roles or accounts","Yes, by its ARN","Yes, but only for groups in the same account","Only with a Condition key"],
 "Principals can be accounts, users, roles, federated users or services. Groups are only a way to attach policies.")
Q("M","direct","Which statement about identity-based and resource-based policies is TRUE?",
 ["Identity-based policies attach to users, groups or roles; resource-based policies attach to resources and specify a Principal","Both types always include a Principal","Resource-based policies can only be attached to IAM users","Identity-based policies are only for EC2"],
 "This difference is a frequent exam topic.")
Q("M","scenario","A company requires every IAM user to use MFA before doing anything except managing their own MFA device. Which approach BEST enforces this?",
 ["Attach a policy that denies all actions except MFA self-management when aws:MultiFactorAuthPresent is false","Enable MFA on the root user only","Set a password policy of 20 characters","Use an SCP to require passwords"],
 "A Deny statement with the condition aws:MultiFactorAuthPresent = false blocks actions until the user has signed in with MFA.")
Q("M","direct","Which TWO elements are REQUIRED in every IAM policy statement? (Choose TWO.)",
 ["Effect","Action (or NotAction)","Condition","Sid","Principal"],
 "Each statement needs Effect and Action/NotAction (and a Resource for identity policies). Sid and Condition are optional; Principal is only for resource-based policies.", k=2)
Q("M","scenario","An admin wants to test whether a user's policies allow ec2:StopInstances before attaching a new policy. Which IAM feature helps without making real API calls?",
 ["IAM policy simulator","IAM credential report","AWS CloudTrail","Amazon Inspector"],
 "The policy simulator evaluates policies against chosen actions and resources and shows whether each is allowed or denied.")
Q("M","calculation","A policy has two statements: one allows s3:* on arn:aws:s3:::data/*, the other denies s3:DeleteObject on arn:aws:s3:::data/*. How many of these three calls succeed: GetObject, PutObject, DeleteObject?",
 ["2","3","1","0"],
 "GetObject and PutObject are allowed. DeleteObject is explicitly denied, and an explicit Deny overrides the Allow.")
Q("M","scenario","An IAM user belongs to two groups. Group A allows s3:GetObject; group B allows ec2:DescribeInstances. Neither denies anything. What can the user do?",
 ["Both s3:GetObject and ec2:DescribeInstances","Only s3:GetObject (first group wins)","Only ec2:DescribeInstances (last group wins)","Nothing, because the groups conflict"],
 "Permissions from all attached policies are combined. Without an explicit Deny, the user gets the union of the allows.")
Q("H","tricky","An identity policy allows s3:GetObject on arn:aws:s3:::finance/* with Condition IpAddress aws:SourceIp 10.0.0.0/16. A user calls GetObject from their home IP 203.0.113.5. What happens?",
 ["Access is denied (implicit deny) because the condition isn't met","Access is allowed because the action matches","Access is allowed but logged as a warning","The request is redirected to a VPC endpoint"],
 "If a condition evaluates to false, the Allow doesn't apply. With no other allow, the request is implicitly denied.")
Q("H","scenario","A bucket policy grants account 222222222222 s3:GetObject on a bucket in account 111111111111. A user in account 222222222222 has NO IAM policy allowing S3. Can the user read objects?",
 ["No, in cross-account access both the resource policy and the caller's identity policy must allow","Yes, the bucket policy is enough","Yes, if the bucket is in the same Region","Only the root user of 222222222222 can"],
 "Granting to the account delegates access to it. The account's admins must still give their users permission with an identity policy.")
Q("H","scenario","A developer has an identity policy allowing s3:* on all resources. The bucket policy for bucket 'hr' explicitly denies s3:GetObject to everyone except the HR role. The developer is in the same account. Can the developer read objects in 'hr'?",
 ["No, the explicit Deny in the bucket policy wins","Yes, s3:* overrides the bucket policy","Yes, same-account users bypass bucket policies","Only if versioning is enabled"],
 "An explicit Deny in any applicable policy overrides every Allow.")
Q("H","direct","Which TWO statements about AWS managed and customer managed policies are TRUE? (Choose TWO.)",
 ["You can't edit an AWS managed policy, but you can copy it into a customer managed policy","Customer managed policies can be attached to many users, groups and roles","AWS managed policies are deleted when the user is deleted","Inline policies support versioning with rollback","Customer managed policies can only be attached to one identity"],
 "AWS managed policies are read-only. Customer managed policies are reusable and versioned; inline policies are neither.", k=2)
Q("H","tricky","A policy uses \"NotAction\": \"iam:*\" with Effect Allow on Resource \"*\". What does this grant?",
 ["Every action in every service EXCEPT IAM actions","Only IAM actions","No actions","Only read actions"],
 "NotAction with Allow grants everything not listed. It's a common way to say 'everything but IAM', as in PowerUserAccess.")
Q("H","scenario","Security wants every S3 call by a group of analysts to be allowed only if the request comes through the company's VPC endpoint vpce-1a2b3c. Where and how should this be enforced MOST reliably?",
 ["A bucket policy that denies requests where aws:SourceVpce is not vpce-1a2b3c","A security group on the analysts' laptops","An IAM password policy","An inline policy with an Allow for s3:* only"],
 "A Deny with the condition aws:SourceVpce on the bucket ensures that no access path except the endpoint works, whatever identity policies allow.")
Q("H","calculation","An account has 30 IAM users in 3 groups (10 each). Each group needs 4 permissions. Option 1: attach 4 policies directly to each user. Option 2: attach 4 policies to each group. How many policy attachments does each option need?",
 ["Option 1: 120; Option 2: 12","Option 1: 30; Option 2: 3","Option 1: 40; Option 2: 4","Option 1: 120; Option 2: 4"],
 "Users: 30 × 4 = 120 attachments. Groups: 3 × 4 = 12. Groups cut management effort a lot.")
Q("H","tricky","Which statement about the root user is TRUE?",
 ["IAM policies can't restrict the root user of a standalone account","The root user can be deleted after creating an admin","Root is subject to permissions boundaries","Root can be added to an IAM group"],
 "Root has unrestricted access that IAM can't limit. Only SCPs in AWS Organizations can restrict a member account's root user.")
Q("H","scenario","A team wants interns to use a predefined AWS policy for read-only access, but wants to remove one sensitive service from it. What is the BEST approach?",
 ["Attach ReadOnlyAccess plus a separate policy that denies the sensitive service","Edit the AWS managed ReadOnlyAccess policy","Give interns root access with MFA","Attach AdministratorAccess with a password policy"],
 "AWS managed policies can't be edited. Adding an explicit Deny (or using a customer managed copy) removes the service.")
Q("H","direct","Which TWO Condition keys are commonly used to require secure access? (Choose TWO.)",
 ["aws:MultiFactorAuthPresent","aws:SecureTransport","aws:RequestedRegionCount","aws:InstanceSize","aws:BucketColor"],
 "aws:MultiFactorAuthPresent checks for MFA; aws:SecureTransport checks for HTTPS. The other keys don't exist.", k=2)
Q("H","scenario","An admin created a user and attached an Allow for ec2:* but the user still can't launch instances. The account is in AWS Organizations, and its OU has an SCP that allows only s3:* and iam:*. Why can't the user launch instances?",
 ["The SCP doesn't allow EC2, so the effective permissions exclude it","IAM needs to propagate for 24 hours","EC2 requires the root user","The user needs an inline policy instead"],
 "Effective permissions are the intersection of the SCP and identity policies. If the SCP doesn't allow EC2, no IAM policy can grant it.")

# ---------------- Session 6: roles, STS, federation, evaluation
session(6)
Q("E","direct","Which AWS service issues temporary security credentials when a role is assumed?",
 ["AWS STS (Security Token Service)","AWS KMS","Amazon Cognito user pools only","AWS Certificate Manager"],
 "STS returns a temporary access key, secret key and session token through AssumeRole and related APIs.")
Q("E","direct","What does an IAM role's trust policy define?",
 ["Who is allowed to assume the role","What actions the role can perform","The role's password","Which Region the role works in"],
 "The trust policy names the principals (services, accounts, users or federated identities) that may call sts:AssumeRole.")
Q("E","direct","How is an IAM role delivered to an EC2 instance?",
 ["Through an instance profile","By copying access keys into user data","By attaching a security group","Through an Elastic IP"],
 "An instance profile is the container that passes a role to EC2. Apps get the credentials from instance metadata.")
Q("E","direct","Does an IAM role have a password or long-term access keys?",
 ["No, it provides temporary credentials when assumed","Yes, a password","Yes, long-term access keys","Yes, both"],
 "Roles have no long-term credentials. They hand out temporary credentials from STS.")
Q("E","direct","Which is the MOST secure way for an application on EC2 to access S3?",
 ["Attach an IAM role to the instance","Store access keys in the application code","Store access keys in an environment file on the instance","Use the root user's keys"],
 "Roles give automatically rotated temporary credentials, so no secrets are stored on the instance.")
Q("E","direct","Which service is used to give MOBILE APP users temporary AWS credentials to upload to S3?",
 ["Amazon Cognito identity pools","IAM groups","AWS Organizations","AWS Artifact"],
 "Cognito identity pools exchange app sign-ins for temporary AWS credentials mapped to IAM roles.")
Q("E","direct","Which AWS service lets workforce users sign in once with corporate credentials to access multiple AWS accounts?",
 ["AWS IAM Identity Center","Amazon Cognito user pools","AWS Secrets Manager","Amazon GuardDuty"],
 "IAM Identity Center (successor to AWS SSO) provides workforce single sign-on across accounts and applications.")
Q("E","direct","What is a permissions boundary?",
 ["The maximum permissions an identity-based policy can grant to a user or role","A policy that grants extra permissions","A firewall around a VPC","An SCP for a single user"],
 "A boundary sets the upper limit. Effective permissions are where the boundary and the identity policy overlap.")
Q("E","direct","When an explicit Deny and an explicit Allow both apply to a request, the result is:",
 ["Deny","Allow","Whichever policy was attached last","An error"],
 "An explicit Deny always overrides any Allow.")
Q("E","direct","If no policy mentions an action, the request is:",
 ["Implicitly denied","Allowed by default","Allowed for read actions only","Sent to the root user for approval"],
 "IAM denies by default. Access needs an explicit Allow.")
Q("E","direct","What is the IAM role that a Lambda function uses to call other AWS services called?",
 ["Execution role","Instance profile","Task execution role","Service control policy"],
 "Lambda assumes its execution role to get permissions, for example to write logs or read DynamoDB.")
Q("E","direct","Which STS API is used to assume a role?",
 ["AssumeRole","GetRole","CreateSession","AttachRolePolicy"],
 "sts:AssumeRole returns temporary credentials for the target role. Variants exist for SAML and web identity.")
Q("E","direct","Which TWO policies does every IAM role have? (Choose TWO.)",
 ["A trust policy","A permissions policy","A bucket policy","A password policy","A service control policy"],
 "The trust policy controls who can assume the role; the permissions policy controls what the role can do.", k=2)
Q("M","scenario","An auditor in account B needs read-only access to resources in account A. What is the BEST approach?",
 ["Create a role in account A that trusts account B, with read-only permissions; the auditor assumes it","Create an IAM user in account A and email the password","Share account A's root credentials","Copy the resources into account B"],
 "Cross-account roles avoid duplicate users and long-term credentials.")
Q("M","scenario","A company has 5,000 employees in Microsoft Active Directory. They need AWS console access without creating 5,000 IAM users. What should be used?",
 ["Federation through IAM Identity Center or SAML 2.0, mapping users to roles","Create 5,000 IAM users","One shared IAM user","Amazon Cognito user pools for employees"],
 "Workforce federation maps corporate identities to IAM roles. Cognito is aimed at customer-facing app users.")
Q("M","tricky","A developer writes a role trust policy but forgets to attach any permissions policy. An EC2 instance assumes the role. What can the instance do?",
 ["Nothing with AWS APIs, because the role has no permissions","Everything, because a trust policy grants full access","Read-only actions by default","Only S3 actions"],
 "The trust policy only controls who can assume the role. Without a permissions policy, every request is implicitly denied.")
Q("M","scenario","Developers must be able to create IAM roles for their applications, but must not create roles with more permissions than they have themselves. What BEST enforces this?",
 ["Require a permissions boundary on any role they create","Give developers AdministratorAccess","Remove all IAM permissions from developers","Use an IAM password policy"],
 "Permissions boundaries let you delegate role creation safely: roles created must carry a boundary that caps their power.")
Q("M","direct","What is the default maximum duration of a session created by sts:AssumeRole, and what range can a role's maximum session duration be set to?",
 ["Default 1 hour; configurable from 1 to 12 hours","Default 12 hours; fixed","Default 15 minutes; up to 1 hour","Default 24 hours; up to 36 hours"],
 "AssumeRole sessions default to 1 hour. A role's maximum session duration can be set between 1 and 12 hours (minimum request 15 minutes).")
Q("M","scenario","An application on EC2 was using hard-coded access keys. The keys leaked on GitHub. What should the architect do to prevent this from happening again?",
 ["Remove the keys, deactivate and delete them, and attach an IAM role to the instance","Rotate the keys monthly but keep them in code","Encrypt the keys in the code","Move the keys to user data"],
 "Roles remove the need for stored keys. Leaked keys must be deactivated immediately.")
Q("M","scenario","An Amazon ECS task needs to read from DynamoDB. Which role should hold the DynamoDB permissions?",
 ["The ECS task role","The task execution role","The EC2 instance profile of a different service","The ECS service-linked role"],
 "The task role is what the application code inside the container uses. The task execution role is for pulling images and writing logs.")
Q("M","calculation","A role's maximum session duration is set to 4 hours. A user calls AssumeRole and requests DurationSeconds=21600. What happens?",
 ["The call fails because 21,600 seconds (6 h) exceeds the role's 4-hour maximum","The session lasts 6 hours","The session is capped silently at 4 hours","The session lasts 1 hour"],
 "21,600 s = 6 hours. Requesting more than the role's maximum session duration returns an error.")
Q("M","direct","Which TWO are valid principals in a role trust policy? (Choose TWO.)",
 ["An AWS service such as ec2.amazonaws.com","Another AWS account","An IAM group","A security group","A VPC"],
 "Trust policies can trust services, accounts, specific users/roles and federated identity providers, but not groups, SGs or VPCs.", k=2)
Q("M","tricky","A user has an identity policy allowing s3:* and a permissions boundary allowing only s3:GetObject. What can the user do in S3?",
 ["Only s3:GetObject","All S3 actions","Nothing","All S3 actions except GetObject"],
 "Effective permissions are where the identity policy and the boundary overlap: s3:* ∩ s3:GetObject = GetObject.")
Q("H","tricky","A user's permissions boundary allows ec2:* and s3:*. Their identity policy allows only dynamodb:*. What can the user do?",
 ["Nothing","EC2, S3 and DynamoDB","Only EC2 and S3","Only DynamoDB"],
 "A boundary grants nothing; it only limits. DynamoDB is outside the boundary, and EC2/S3 aren't allowed by the identity policy. The overlap is empty.")
Q("H","scenario","Account A (prod) has an S3 bucket. A role in account B (dev) needs to read it. The bucket policy in A allows the role's ARN to call s3:GetObject. The role in B has no S3 permissions in its identity policy. Can the role read the objects?",
 ["No, cross-account access needs an Allow in both the bucket policy and the role's identity policy","Yes, the bucket policy alone is enough","Yes, because roles bypass bucket policies","Only through an SCP"],
 "For cross-account access, the resource policy (in A) and the principal's identity policy (in B) must both allow the action.")
Q("H","scenario","A web app with 2 million customers must let each signed-in customer upload only to their own folder in an S3 bucket. Which design is BEST?",
 ["Cognito identity pools with an IAM role whose policy uses the ${cognito-identity.amazonaws.com:sub} variable in the resource path","Create one IAM user per customer","Share one IAM user's keys in the mobile app","Make the bucket public-write"],
 "Cognito gives temporary credentials per user. Policy variables restrict each identity to its own prefix. IAM users don't scale to millions and embedded keys are insecure.")
Q("H","tricky","An SCP allows ec2:*. A permissions boundary allows ec2:Describe*. The identity policy allows ec2:* and explicitly denies ec2:DescribeImages. Which call succeeds?",
 ["ec2:DescribeInstances","ec2:RunInstances","ec2:DescribeImages","ec2:TerminateInstances"],
 "RunInstances and TerminateInstances fall outside the boundary. DescribeImages is explicitly denied. Only DescribeInstances is allowed by all three layers.")
Q("H","scenario","A third-party SaaS vendor needs to assume a role in your account. You worry that another of the vendor's customers could trick the vendor into accessing your account (the 'confused deputy' problem). What should you add to the trust policy?",
 ["A Condition requiring a unique sts:ExternalId agreed with the vendor","An IP-based Deny for all of the vendor's IPs","MFA for the vendor's root user","A permissions boundary on your root user"],
 "An external ID in the trust policy condition makes sure the vendor assumes your role only on your behalf.")
Q("H","direct","Which TWO statements about instance metadata and roles are TRUE? (Choose TWO.)",
 ["Applications on EC2 can get role credentials from the instance metadata service","IMDSv2 uses session tokens to help protect against SSRF attacks","Role credentials obtained from metadata never expire","Instance profiles can hold multiple roles at once","Metadata is reachable from the internet"],
 "Role credentials are temporary and rotated automatically. IMDSv2 needs a session token, and metadata is only reachable from the instance.", k=2)
Q("H","scenario","Employees use Okta (SAML 2.0) and need access to 30 AWS accounts with different permission levels. The company wants central management of who gets which permissions in which account. Which is BEST?",
 ["IAM Identity Center connected to Okta, with permission sets assigned per account","A SAML provider and roles created by hand in each of the 30 accounts","IAM users in a central account with long-term keys","Cognito user pools"],
 "Identity Center centralises workforce access across an organisation's accounts with permission sets, connected to an external IdP.")
Q("H","tricky","An S3 bucket policy (same account) allows user Bob s3:GetObject. Bob's identity policy contains no S3 permissions. No Deny exists anywhere. Can Bob read objects?",
 ["Yes, within the same account an Allow in either the identity or the resource policy is enough","No, both policies must allow","No, bucket policies only apply cross-account","Only with MFA"],
 "In the same account, an Allow in the resource-based policy alone grants access. Cross-account access needs both sides.")
Q("H","scenario","A Lambda function in account A needs to put objects into a bucket in account B, and the objects must be owned by account B. Which approach is BEST today?",
 ["Have the function assume a role in account B that has s3:PutObject permission","Give the Lambda execution role in A an inline policy only","Make the bucket public-write","Use account B's root access keys in the function"],
 "Assuming a role in B means objects are written by B's principal. Alternatively, Object Ownership 'bucket owner enforced' with a bucket policy also works. Public write and root keys are insecure.")
Q("H","calculation","A batch job runs for 9 hours and uses AssumeRole credentials. The role's maximum session duration is 12 hours and the job requests DurationSeconds=28800. Will the credentials last the whole job?",
 ["No, 28,800 s is 8 hours; the job must refresh credentials or request 9+ hours","Yes, credentials last until the job finishes","Yes, sessions always last 12 hours","No, AssumeRole sessions last at most 1 hour"],
 "28,800 ÷ 3,600 = 8 hours, shorter than the 9-hour job. The job should request ≥ 32,400 s (within the 12-hour maximum) or refresh credentials.")
Q("H","tricky","Which is the correct order of IAM policy evaluation logic?",
 ["Check for explicit Deny → check that SCPs, boundaries and session policies allow → check for an explicit Allow → otherwise implicit deny","Check for Allow first → then Deny → then default allow","Evaluate only the most recently attached policy","Evaluate only resource-based policies"],
 "Deny beats Allow beats nothing: an explicit Deny ends the evaluation; every guardrail must allow; then an explicit Allow is needed.")
Q("H","scenario","An application on EC2 occasionally fails with ExpiredToken errors when calling DynamoDB after running for many hours. It reads credentials once at startup from instance metadata and caches them forever. What is the BEST fix?",
 ["Use the AWS SDK's default credential provider, which refreshes role credentials automatically","Switch to IAM user access keys","Increase the instance size","Attach a second instance profile"],
 "Instance role credentials rotate. SDK credential providers refresh them before expiry; caching them forever causes ExpiredToken errors.")
Q("H","scenario","Developers can create IAM roles if the roles have the boundary 'DevBoundary'. A developer tries to remove the boundary from a role they created. How do you prevent this?",
 ["Deny iam:DeleteRolePermissionsBoundary and iam:PutRolePermissionsBoundary unless the boundary is DevBoundary in the developers' policy","Use a password policy","Enable MFA on the root user","Add the developers to a group with ReadOnlyAccess"],
 "A safe delegation pattern also denies changing or removing the boundary, so developers can't escalate their privileges.")
Q("M","tricky","An exam option says: 'Store the IAM user's access keys in the AMI so every new instance has credentials.' Which statement BEST explains why this is wrong?",
 ["Long-term keys baked into AMIs can leak and don't rotate; use an instance profile role instead","AMIs can't store files","Access keys only work in us-east-1","Instance profiles are deprecated"],
 "Any option that stores long-term keys on instances, in code or in AMIs is a security anti-pattern.")

# ---------------- Session 7: best practices, Organizations, SCPs
session(7)
Q("E","direct","Which IAM report lists all users and the status of their passwords, MFA devices and access keys?",
 ["IAM credential report","IAM Access Analyzer","AWS Cost and Usage Report","CloudTrail Lake"],
 "The credential report is a CSV at account level covering password, MFA and access key status for every user.")
Q("E","direct","Which feature shows when an IAM identity last used each AWS service?",
 ["Access Advisor (last accessed information)","Credential report","AWS Budgets","AWS Artifact"],
 "Access Advisor shows the services an identity can access and when it last used each one, which helps remove unused permissions.")
Q("E","direct","Which AWS Organizations feature sets the maximum permissions for member accounts?",
 ["Service control policies (SCPs)","Permissions boundaries","Inline policies","Bucket policies"],
 "SCPs act as guardrails for all principals in member accounts, including the root user.")
Q("E","direct","Do SCPs grant permissions?",
 ["No, they only limit the maximum available permissions","Yes, they grant permissions to all users","Yes, but only to the root user","Only in the management account"],
 "SCPs never grant. Identity or resource policies must still allow the action.")
Q("E","direct","What does the principle of least privilege mean?",
 ["Grant only the permissions needed to perform a task","Grant administrator access to save time","Grant permissions only to the root user","Remove all permissions from all users"],
 "Least privilege reduces the damage from compromised credentials or mistakes.")
Q("E","direct","Which AWS Organizations feature combines bills from all member accounts and shares volume discounts?",
 ["Consolidated billing","SCPs","Tag policies","AWS Budgets"],
 "Consolidated billing gives one bill, and combined usage counts towards volume pricing tiers.")
Q("E","direct","How many access keys can an IAM user have at the same time?",
 ["2","1","5","Unlimited"],
 "Two keys let you rotate: create the new key, update the apps, then deactivate and delete the old one.")
Q("E","direct","Which service finds resources such as S3 buckets or IAM roles that are shared with external entities?",
 ["IAM Access Analyzer","IAM credential report","Amazon Inspector","AWS Shield"],
 "Access Analyzer analyses resource policies and reports access granted to principals outside your account or organisation.")
Q("E","direct","In AWS Organizations, accounts can be grouped hierarchically into:",
 ["Organizational units (OUs)","IAM groups","Placement groups","Resource groups"],
 "OUs organise accounts so SCPs and other policies can be applied at different levels.")
Q("E","direct","Which TWO are IAM best practices? (Choose TWO.)",
 ["Prefer temporary credentials (roles) over long-term access keys","Remove unused users, roles and credentials regularly","Share IAM users among team members","Use the root user for daily administration","Embed access keys in application code"],
 "Temporary credentials and regular cleanup reduce risk. The other options are anti-patterns.", k=2)
Q("E","direct","Which service records API calls made in your account, including who made them and when?",
 ["AWS CloudTrail","IAM Access Analyzer","Amazon CloudWatch Logs Insights","AWS Config Rules only"],
 "CloudTrail records API activity across the account for auditing.")
Q("E","direct","Do SCPs apply to the management account of an AWS Organization?",
 ["No, SCPs don't restrict the management account","Yes, always","Only to its root user","Only if all features are enabled"],
 "SCPs affect member accounts only. That's one reason to keep workloads out of the management account.")
Q("E","direct","Which AWS Organizations feature set must be enabled to use SCPs?",
 ["All features","Consolidated billing only","IAM Identity Center only","Billing alarms"],
 "SCPs need the organisation to have 'all features' enabled, not just consolidated billing.")
Q("M","scenario","A security team must stop every account in the 'Production' OU, including administrators, from disabling CloudTrail. What is the BEST solution?",
 ["Attach an SCP to the Production OU that denies cloudtrail:StopLogging and cloudtrail:DeleteTrail","Attach a Deny IAM policy to every admin user in every account","Enable MFA for all administrators","Use IAM Access Analyzer"],
 "One SCP on the OU applies to every principal in all its member accounts, including root and administrators.")
Q("M","scenario","A company must make sure no resources are launched outside eu-west-1 and eu-central-1 in any member account. What should they use?",
 ["An SCP denying actions when aws:RequestedRegion is not one of the two Regions (exempting global services)","A permissions boundary on every user","Separate IAM password policies per Region","AWS Budgets per Region"],
 "Region restriction SCPs use aws:RequestedRegion. Global services such as IAM, CloudFront and Route 53 must be excluded or they break.")
Q("M","tricky","An SCP on an OU allows only s3:* and ec2:*. An IAM user in that OU has AdministratorAccess. Can the user create a DynamoDB table?",
 ["No, the SCP caps permissions to S3 and EC2","Yes, AdministratorAccess overrides SCPs","Yes, DynamoDB is a global service","Only from the console"],
 "Effective permissions are the overlap of the SCP and the IAM policies. DynamoDB isn't allowed by the SCP.")
Q("M","scenario","An admin needs to find IAM users who have console passwords but no MFA, across one account, and export the result as a spreadsheet. Which tool is BEST?",
 ["IAM credential report","Access Advisor","CloudTrail event history","IAM policy simulator"],
 "The credential report is a CSV with columns for password_enabled and mfa_active.")
Q("M","scenario","A role has the policy AmazonS3FullAccess but Access Advisor shows it has only used S3 GetObject and PutObject in 90 days. What should the architect do to follow least privilege?",
 ["Replace the policy with a custom policy allowing only the used actions (Access Analyzer can generate one from CloudTrail)","Leave it, because the role works","Add AdministratorAccess for flexibility","Delete the role"],
 "Use last-accessed data and Access Analyzer policy generation to narrow permissions to what's actually used.")
Q("M","direct","Which TWO are capabilities of IAM Access Analyzer? (Choose TWO.)",
 ["Identify resources shared with external principals","Validate policies against IAM grammar and best practices","Patch EC2 operating systems","Generate billing alerts","Encrypt S3 objects"],
 "Access Analyzer covers external and unused access findings, policy validation and policy generation.", k=2)
Q("M","tricky","An SCP denies ec2:TerminateInstances for an OU. Does it affect service-linked roles that AWS services use in those accounts?",
 ["No, SCPs don't restrict service-linked roles","Yes, all principals including service-linked roles","Only if the role is used by Auto Scaling","Only in the management account"],
 "SCPs don't apply to service-linked roles, so AWS services can keep working.")
Q("M","calculation","An organisation has 4 member accounts spending $3,000, $2,000, $4,000 and $1,000 per month on the same service. With consolidated billing, the service's price drops after $8,000 of combined monthly use. Which statement is correct?",
 ["Combined spend of $10,000 crosses the $8,000 tier, so the organisation gets the discounted rate on usage above the tier","No account crosses $8,000, so no discount applies","Only the $4,000 account gets the discount","Consolidated billing prevents tiered pricing"],
 "Consolidated billing aggregates usage across accounts, so the $10,000 combined total reaches the volume tier that no single account reaches alone.")
Q("M","scenario","An access key for a CI/CD IAM user must be rotated without downtime. What is the correct sequence?",
 ["Create a second key, update the pipeline, confirm it works, deactivate the old key, then delete it","Delete the old key, then create a new key","Deactivate the user, then create a new user","Rotate the root access key"],
 "Having two keys allows overlap. Deactivate before deleting so you can roll back if something still uses the old key.")
Q("M","scenario","A company wants new accounts automatically placed under baseline guardrails such as SCPs and logging when created. Which service BEST provides this multi-account landing zone?",
 ["AWS Control Tower","AWS Artifact","IAM credential report","Amazon Inspector"],
 "Control Tower sets up a well-architected multi-account environment on Organizations with preconfigured guardrails.")
Q("H","scenario","A company must prevent every member account's root user from making any API calls, except in an emergency approved by security. Which approach BEST meets this?",
 ["Apply an SCP that denies all actions when the principal is the root user (aws:PrincipalArn matches root), removing it during approved emergencies","Delete the root user in every account","Attach a Deny IAM policy to the root user","Use permissions boundaries on root"],
 "SCPs are the only policy type that can restrict a member account's root user. Root can't be deleted, and IAM policies can't be attached to root.")
Q("H","tricky","An SCP attached to the organisation root allows '*'. An SCP on OU 'Dev' denies s3:DeleteBucket. An account in Dev has an IAM user with AdministratorAccess. Which statement is TRUE?",
 ["The user can do everything except s3:DeleteBucket","The user can delete buckets because the root SCP allows everything","The user can do nothing because two SCPs conflict","Only the management account is affected"],
 "SCPs at each level filter permissions. The explicit Deny at the OU removes DeleteBucket; everything else stays allowed by both.")
Q("H","scenario","An auditor reports that an S3 bucket allows access from an account outside the organisation. The team needs to find ALL such resources (buckets, KMS keys, IAM roles, SQS queues) across the organisation continuously. Which is BEST?",
 ["Enable IAM Access Analyzer with the organisation as the zone of trust","Run the IAM credential report weekly","Check each bucket policy by hand","Enable consolidated billing"],
 "Access Analyzer with an organisation zone of trust flags any resource shared outside the organisation, continuously.")
Q("H","tricky","An SCP on an OU contains only: Effect Deny, Action ec2:*, Condition StringNotEquals ec2:InstanceType [t3.micro, t3.small]. The default FullAWSAccess SCP is also attached. An admin tries to launch an m5.large. What happens?",
 ["Denied, because the instance type isn't in the allowed list","Allowed, because FullAWSAccess allows everything","Allowed only in the management account","Allowed if the user has MFA"],
 "The explicit Deny in the SCP applies to any EC2 action whose instance type isn't t3.micro or t3.small. Deny beats Allow.")
Q("H","direct","Which TWO statements about AWS Organizations are TRUE? (Choose TWO.)",
 ["SCPs can restrict the root user of member accounts","Reserved Instance and Savings Plans discounts can be shared across accounts with consolidated billing","SCPs grant permissions to member accounts","SCPs apply to the management account","An account can belong to two organisations at once"],
 "SCPs cap member accounts, including root, and consolidated billing shares commitment discounts. SCPs never grant, never affect the management account, and accounts belong to only one organisation.", k=2)
Q("H","scenario","A developer's laptop was stolen. It held long-term access keys for their IAM user. What should the security team do FIRST?",
 ["Deactivate the access keys immediately, then review CloudTrail for misuse","Delete the developer's IAM user and wait","Enable MFA on the root user","Rotate the account password policy"],
 "Contain the risk first by deactivating the compromised keys, then investigate activity in CloudTrail.")
Q("H","scenario","A company has 200 accounts and wants each team to manage IAM in its own account while the central security team keeps a few non-negotiable rules (no leaving approved Regions, no disabling GuardDuty). Which design is BEST?",
 ["AWS Organizations with SCPs on OUs for the central rules, and team-managed IAM inside each account","One account with 200 IAM groups","Permissions boundaries managed by hand in each account","A shared admin IAM user across all accounts"],
 "SCPs give central guardrails that account admins can't override, while teams keep day-to-day IAM autonomy.")
Q("H","calculation","An IAM credential report shows 50 users: 35 have MFA, 10 have access keys older than 90 days, and 4 of those 10 also lack MFA. How many users have at least one problem (no MFA or an old key)?",
 ["21","25","15","19"],
 "No MFA = 50 − 35 = 15. Old keys = 10. The overlap (both problems) = 4. Users with at least one problem = 15 + 10 − 4 = 21.")
Q("H","tricky","A team says: 'We'll use an SCP to give the Dev OU access to DynamoDB.' Why won't this work on its own?",
 ["SCPs don't grant permissions; IAM policies in the accounts must allow DynamoDB","SCPs can only be attached to the management account","DynamoDB isn't supported by SCPs","SCPs need MFA to work"],
 "An SCP that allows DynamoDB only makes it AVAILABLE. Users still need IAM policies granting it.")
Q("H","scenario","In the IAM lab, user-2 belongs to EC2-Support with AmazonEC2ReadOnlyAccess. User-2 can view instances but gets an error when clicking 'Stop instance'. Which change lets user-2 stop instances while following least privilege?",
 ["Add a policy allowing only ec2:StopInstances (and StartInstances if needed) to user-2's group","Attach AdministratorAccess to user-2","Move user-2 to the S3-Support group","Give user-2 root credentials"],
 "Grant just the missing actions, not broad admin rights.")
Q("H","scenario","A company wants to block creation of IAM users with long-term access keys in all member accounts and push everyone to IAM Identity Center. What is the MOST effective control?",
 ["An SCP denying iam:CreateAccessKey (and optionally iam:CreateUser) in member accounts","A password policy requiring 20 characters","A CloudWatch alarm on new users","An AWS Budget"],
 "Preventive SCPs stop the action across all accounts. Alarms only detect it after the fact.")
Q("H","direct","Which TWO statements about the IAM credential report and Access Advisor are TRUE? (Choose TWO.)",
 ["The credential report covers all IAM users in the account","Access Advisor helps identify unused services for an identity","The credential report shows which S3 buckets are public","Access Advisor rotates keys automatically","The credential report covers all accounts in the organisation automatically"],
 "The credential report is per account and user-focused. Access Advisor shows service last-accessed data. Neither rotates keys or reports bucket exposure.", k=2)
Q("M","tricky","An SCP denies 'iam:*' for an OU. Can administrators in those accounts still create IAM roles?",
 ["No, all IAM actions are denied by the SCP","Yes, because AdministratorAccess overrides it","Yes, roles are exempt from SCPs","Only from the CLI"],
 "SCP Denies apply to all principals in member accounts, including administrators.")

# ---------------- extra mix (sessions 5-7)
session(5)
Q("E","direct","What does the Resource element in an IAM policy specify?",
 ["The ARN(s) of the AWS resources the statement applies to","The user the policy is attached to","The Region where the policy is stored","The MFA device to use"],
 "Resource identifies objects such as arn:aws:s3:::bucket/* or a specific EC2 instance ARN.")
Q("M","scenario","A support team needs read-only access to all services. The company wants the least effort to maintain the policy as AWS launches new services. Which option is BEST?",
 ["Attach the AWS managed ReadOnlyAccess policy to a support group","Write a customer managed policy listing every Describe/Get/List action","Attach inline policies to each user","Give AdministratorAccess with MFA"],
 "AWS managed job-function policies are updated by AWS as new services launch, so there's no maintenance.")
Q("M","tricky","Which statement about IAM users and the root user is TRUE?",
 ["A new IAM user has no permissions until a policy grants them","A new IAM user has read-only access by default","IAM users inherit root permissions","IAM users can't have MFA"],
 "IAM is deny-by-default: new users can do nothing until permissions are attached.")
Q("H","scenario","A bucket policy contains: Deny s3:PutObject when the s3:x-amz-server-side-encryption header is not 'aws:kms'. A user with s3:* uploads a file without any encryption header. Assuming default bucket encryption is SSE-S3, what happens?",
 ["The upload is denied, because the request lacks the required header","The upload succeeds and uses SSE-S3","The upload succeeds and uses SSE-KMS","The upload is quarantined"],
 "Policy conditions are checked against the request itself. Without the header, the Deny condition matches. Default encryption doesn't change what's in the request.")
session(6)
Q("M","scenario","A company uses an EC2 fleet that must call S3 and DynamoDB. Today each instance stores the same access key. Which change improves security the MOST with the least code change?",
 ["Attach an IAM role with S3 and DynamoDB permissions through an instance profile, and let the SDK pick up the credentials","Encrypt the keys with KMS","Rotate the keys every 30 days","Move the keys to Secrets Manager and keep using the same IAM user"],
 "SDKs automatically use instance role credentials, so removing stored keys usually needs no code change.")
Q("M","direct","Which identity source does Amazon Cognito user pools provide?",
 ["A user directory for sign-up and sign-in to your applications","AWS account single sign-on for employees","Service control policies","EC2 key pairs"],
 "User pools are a customer identity directory. Identity pools exchange tokens for AWS credentials.")
Q("H","tricky","A role in account A trusts account B ('Principal': {'AWS': 'arn:aws:iam::B:root'}). Which users in account B can assume the role?",
 ["Only principals in B whose own IAM policies allow sts:AssumeRole on that role","Every user in account B automatically","Only the root user of account B","No one, because :root means root only"],
 "Trusting the account delegates the decision to B's administrators: users in B also need permission to call AssumeRole on the role.")
Q("H","scenario","A security engineer wants to make sure any session created by assuming 'AdminRole' always had MFA. Where should this be enforced?",
 ["In AdminRole's trust policy, with a Condition requiring aws:MultiFactorAuthPresent = true","In the permissions policy of AdminRole with a Deny on sts:*","In the account password policy","In an S3 bucket policy"],
 "The trust policy controls who may assume the role and under what conditions, such as requiring MFA.")
session(7)
Q("M","scenario","After a reorganisation, many roles keep permissions for services they no longer use. The security team wants to remove unused permissions with evidence. Which TWO tools help MOST? (Choose TWO.)",
 ["Access Advisor (last accessed data)","IAM Access Analyzer unused access findings","AWS Budgets","Amazon CloudFront","AWS Outposts"],
 "Both show which permissions and services haven't been used, so they can be removed safely.", k=2)
Q("M","direct","Which statement about the management account in AWS Organizations is a best practice?",
 ["Use it only for organisation administration and billing, not for workloads","Run production workloads in it so SCPs protect them","Share its root user with every team","Disable CloudTrail in it"],
 "SCPs don't protect the management account, so keep workloads out of it and limit who can access it.")
Q("M","calculation","A company rotates access keys every 90 days. A key was created on 1 January. Using 2 keys with a 7-day overlap, by what date must the new key be created to finish rotation by day 90 (31 March in a non-leap year)?",
 ["24 March","31 March","1 March","7 April"],
 "Day 90 is 31 March. Creating the new key 7 days earlier (24 March) lets apps switch over before the old key is deactivated on 31 March.")
Q("H","scenario","An organisation wants to prevent anyone in member accounts from making S3 buckets public, even administrators, and also prevent them from turning off account-level S3 Block Public Access. Which combination is BEST?",
 ["Enable S3 Block Public Access at account level and use an SCP to deny s3:PutAccountPublicAccessBlock","Use bucket policies in every bucket","Use IAM password policies","Use AWS Budgets alerts"],
 "Account-level Block Public Access prevents public buckets, and the SCP stops admins from switching it off.")
