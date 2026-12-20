# Chapter 3: Identity and access management (IAM)

120 questions. Click **Show answer** to check yourself.

## Easy

### C3-001 · direct · session 5

Is AWS IAM a Regional or global service?

- **A.** Regional
- **B.** Per Availability Zone
- **C.** Per VPC
- **D.** Global

<details><summary>Show answer</summary>

**Answer: D**

IAM users, groups, roles and policies are global and apply across all Regions.

</details>

### C3-002 · direct · session 5

What can an IAM group contain?

- **A.** Users and roles
- **B.** Users and other groups
- **C.** IAM users only
- **D.** Roles only

<details><summary>Show answer</summary>

**Answer: C**

Groups hold users only. Groups can't be nested and roles can't be members.

</details>

### C3-003 · direct · session 5

Which policy element states whether a statement allows or denies access?

- **A.** Resource
- **B.** Effect
- **C.** Action
- **D.** Principal

<details><summary>Show answer</summary>

**Answer: B**

Effect is either Allow or Deny.

</details>

### C3-004 · direct · session 5

Which policy element lists API operations such as s3:GetObject?

- **A.** Condition
- **B.** Effect
- **C.** Resource
- **D.** Action

<details><summary>Show answer</summary>

**Answer: D**

The Action element names the service actions the statement covers.

</details>

### C3-005 · direct · session 5

Which policy element is used to restrict access to requests from a specific IP range?

- **A.** Action
- **B.** Version
- **C.** Condition
- **D.** Effect

<details><summary>Show answer</summary>

**Answer: C**

Conditions such as aws:SourceIp add extra rules for when a statement applies.

</details>

### C3-006 · direct · session 5

Which type of policy includes a Principal element?

- **A.** Resource-based policy (for example an S3 bucket policy)
- **B.** Permissions boundary
- **C.** Identity-based policy attached to a user
- **D.** AWS managed policy attached to a group

<details><summary>Show answer</summary>

**Answer: A**

Resource-based policies name WHO gets access (the Principal). Identity-based policies apply to the identity they're attached to.

</details>

### C3-007 · direct · session 5

Which policy type is deleted automatically when the identity it is attached to is deleted?

- **A.** Inline policy
- **B.** AWS managed policy
- **C.** Customer managed policy
- **D.** Service control policy

<details><summary>Show answer</summary>

**Answer: A**

Inline policies are embedded in a single identity and share its lifecycle.

</details>

### C3-008 · direct · session 5

Which credential type does an IAM user use to sign in to the AWS Management Console?

- **A.** Username and password (plus MFA if configured)
- **B.** An X.509 certificate only
- **C.** Access key ID and secret access key
- **D.** An SSH key pair

<details><summary>Show answer</summary>

**Answer: A**

Console sign-in uses a password. Access keys are for programmatic access (CLI/SDK).

</details>

### C3-009 · direct · session 5

Which TWO are valid MFA device types for IAM users? (Choose TWO.)

- **A.** Virtual authenticator app
- **B.** An Elastic IP address
- **C.** FIDO security key (passkey)
- **D.** A second password
- **E.** SMS to any landline

<details><summary>Show answer</summary>

**Answer: A, C**

IAM supports virtual MFA apps, FIDO security keys / passkeys and hardware TOTP tokens.

</details>

### C3-010 · direct · session 5

Which IAM feature enforces minimum length and complexity for IAM user passwords?

- **A.** Access Analyzer
- **B.** Account password policy
- **C.** Service control policy
- **D.** Permissions boundary

<details><summary>Show answer</summary>

**Answer: B**

The account password policy sets length, complexity, expiry and reuse rules for IAM users.

</details>

### C3-011 · direct · session 5

Who maintains and updates AWS managed policies?

- **A.** AWS Organizations
- **B.** AWS
- **C.** The customer
- **D.** AWS Support on request

<details><summary>Show answer</summary>

**Answer: B**

AWS creates and updates AWS managed policies. You can attach them but can't edit them.

</details>

### C3-012 · direct · session 5

What is the 'Version' value used in current IAM policy documents?

- **A.** 2012-10-17
- **B.** 2008-10-17
- **C.** 2023-01-01
- **D.** v1

<details><summary>Show answer</summary>

**Answer: A**

"2012-10-17" is the current policy language version and should always be used.

</details>

### C3-013 · direct · session 5

What is the BEST way to give 20 developers the same permissions?

- **A.** Attach an inline policy to each user
- **B.** Share one IAM user among the developers
- **C.** Create a group, attach the policy to the group, and add the developers
- **D.** Use the root account

<details><summary>Show answer</summary>

**Answer: C**

Groups make permission management simple and consistent for many users.

</details>

### C3-036 · direct · session 6

Which AWS service issues temporary security credentials when a role is assumed?

- **A.** Amazon Cognito user pools only
- **B.** AWS KMS
- **C.** AWS STS (Security Token Service)
- **D.** AWS Certificate Manager

<details><summary>Show answer</summary>

**Answer: C**

STS returns a temporary access key, secret key and session token through AssumeRole and related APIs.

</details>

### C3-037 · direct · session 6

What does an IAM role's trust policy define?

- **A.** The role's password
- **B.** Which Region the role works in
- **C.** Who is allowed to assume the role
- **D.** What actions the role can perform

<details><summary>Show answer</summary>

**Answer: C**

The trust policy names the principals (services, accounts, users or federated identities) that may call sts:AssumeRole.

</details>

### C3-038 · direct · session 6

How is an IAM role delivered to an EC2 instance?

- **A.** Through an Elastic IP
- **B.** Through an instance profile
- **C.** By copying access keys into user data
- **D.** By attaching a security group

<details><summary>Show answer</summary>

**Answer: B**

An instance profile is the container that passes a role to EC2. Apps get the credentials from instance metadata.

</details>

### C3-039 · direct · session 6

Does an IAM role have a password or long-term access keys?

- **A.** Yes, long-term access keys
- **B.** No, it provides temporary credentials when assumed
- **C.** Yes, both
- **D.** Yes, a password

<details><summary>Show answer</summary>

**Answer: B**

Roles have no long-term credentials. They hand out temporary credentials from STS.

</details>

### C3-040 · direct · session 6

Which is the MOST secure way for an application on EC2 to access S3?

- **A.** Use the root user's keys
- **B.** Store access keys in an environment file on the instance
- **C.** Store access keys in the application code
- **D.** Attach an IAM role to the instance

<details><summary>Show answer</summary>

**Answer: D**

Roles give automatically rotated temporary credentials, so no secrets are stored on the instance.

</details>

### C3-041 · direct · session 6

Which service is used to give MOBILE APP users temporary AWS credentials to upload to S3?

- **A.** Amazon Cognito identity pools
- **B.** AWS Artifact
- **C.** AWS Organizations
- **D.** IAM groups

<details><summary>Show answer</summary>

**Answer: A**

Cognito identity pools exchange app sign-ins for temporary AWS credentials mapped to IAM roles.

</details>

### C3-042 · direct · session 6

Which AWS service lets workforce users sign in once with corporate credentials to access multiple AWS accounts?

- **A.** Amazon Cognito user pools
- **B.** Amazon GuardDuty
- **C.** AWS IAM Identity Center
- **D.** AWS Secrets Manager

<details><summary>Show answer</summary>

**Answer: C**

IAM Identity Center (successor to AWS SSO) provides workforce single sign-on across accounts and applications.

</details>

### C3-043 · direct · session 6

What is a permissions boundary?

- **A.** A policy that grants extra permissions
- **B.** The maximum permissions an identity-based policy can grant to a user or role
- **C.** An SCP for a single user
- **D.** A firewall around a VPC

<details><summary>Show answer</summary>

**Answer: B**

A boundary sets the upper limit. Effective permissions are where the boundary and the identity policy overlap.

</details>

### C3-044 · direct · session 6

When an explicit Deny and an explicit Allow both apply to a request, the result is:

- **A.** Allow
- **B.** Whichever policy was attached last
- **C.** Deny
- **D.** An error

<details><summary>Show answer</summary>

**Answer: C**

An explicit Deny always overrides any Allow.

</details>

### C3-045 · direct · session 6

If no policy mentions an action, the request is:

- **A.** Allowed by default
- **B.** Implicitly denied
- **C.** Allowed for read actions only
- **D.** Sent to the root user for approval

<details><summary>Show answer</summary>

**Answer: B**

IAM denies by default. Access needs an explicit Allow.

</details>

### C3-046 · direct · session 6

What is the IAM role that a Lambda function uses to call other AWS services called?

- **A.** Task execution role
- **B.** Instance profile
- **C.** Service control policy
- **D.** Execution role

<details><summary>Show answer</summary>

**Answer: D**

Lambda assumes its execution role to get permissions, for example to write logs or read DynamoDB.

</details>

### C3-047 · direct · session 6

Which STS API is used to assume a role?

- **A.** CreateSession
- **B.** GetRole
- **C.** AttachRolePolicy
- **D.** AssumeRole

<details><summary>Show answer</summary>

**Answer: D**

sts:AssumeRole returns temporary credentials for the target role. Variants exist for SAML and web identity.

</details>

### C3-048 · direct · session 6

Which TWO policies does every IAM role have? (Choose TWO.)

- **A.** A bucket policy
- **B.** A permissions policy
- **C.** A service control policy
- **D.** A trust policy
- **E.** A password policy

<details><summary>Show answer</summary>

**Answer: B, D**

The trust policy controls who can assume the role; the permissions policy controls what the role can do.

</details>

### C3-073 · direct · session 7

Which IAM report lists all users and the status of their passwords, MFA devices and access keys?

- **A.** CloudTrail Lake
- **B.** IAM Access Analyzer
- **C.** IAM credential report
- **D.** AWS Cost and Usage Report

<details><summary>Show answer</summary>

**Answer: C**

The credential report is a CSV at account level covering password, MFA and access key status for every user.

</details>

### C3-074 · direct · session 7

Which feature shows when an IAM identity last used each AWS service?

- **A.** Access Advisor (last accessed information)
- **B.** AWS Artifact
- **C.** Credential report
- **D.** AWS Budgets

<details><summary>Show answer</summary>

**Answer: A**

Access Advisor shows the services an identity can access and when it last used each one, which helps remove unused permissions.

</details>

### C3-075 · direct · session 7

Which AWS Organizations feature sets the maximum permissions for member accounts?

- **A.** Bucket policies
- **B.** Inline policies
- **C.** Permissions boundaries
- **D.** Service control policies (SCPs)

<details><summary>Show answer</summary>

**Answer: D**

SCPs act as guardrails for all principals in member accounts, including the root user.

</details>

### C3-076 · direct · session 7

Do SCPs grant permissions?

- **A.** Yes, they grant permissions to all users
- **B.** Only in the management account
- **C.** Yes, but only to the root user
- **D.** No, they only limit the maximum available permissions

<details><summary>Show answer</summary>

**Answer: D**

SCPs never grant. Identity or resource policies must still allow the action.

</details>

### C3-077 · direct · session 7

What does the principle of least privilege mean?

- **A.** Grant only the permissions needed to perform a task
- **B.** Grant administrator access to save time
- **C.** Grant permissions only to the root user
- **D.** Remove all permissions from all users

<details><summary>Show answer</summary>

**Answer: A**

Least privilege reduces the damage from compromised credentials or mistakes.

</details>

### C3-078 · direct · session 7

Which AWS Organizations feature combines bills from all member accounts and shares volume discounts?

- **A.** Tag policies
- **B.** Consolidated billing
- **C.** SCPs
- **D.** AWS Budgets

<details><summary>Show answer</summary>

**Answer: B**

Consolidated billing gives one bill, and combined usage counts towards volume pricing tiers.

</details>

### C3-079 · direct · session 7

How many access keys can an IAM user have at the same time?

- **A.** 1
- **B.** Unlimited
- **C.** 2
- **D.** 5

<details><summary>Show answer</summary>

**Answer: C**

Two keys let you rotate: create the new key, update the apps, then deactivate and delete the old one.

</details>

### C3-080 · direct · session 7

Which service finds resources such as S3 buckets or IAM roles that are shared with external entities?

- **A.** IAM credential report
- **B.** AWS Shield
- **C.** IAM Access Analyzer
- **D.** Amazon Inspector

<details><summary>Show answer</summary>

**Answer: C**

Access Analyzer analyses resource policies and reports access granted to principals outside your account or organisation.

</details>

### C3-081 · direct · session 7

In AWS Organizations, accounts can be grouped hierarchically into:

- **A.** Resource groups
- **B.** Placement groups
- **C.** Organizational units (OUs)
- **D.** IAM groups

<details><summary>Show answer</summary>

**Answer: C**

OUs organise accounts so SCPs and other policies can be applied at different levels.

</details>

### C3-082 · direct · session 7

Which TWO are IAM best practices? (Choose TWO.)

- **A.** Prefer temporary credentials (roles) over long-term access keys
- **B.** Use the root user for daily administration
- **C.** Share IAM users among team members
- **D.** Remove unused users, roles and credentials regularly
- **E.** Embed access keys in application code

<details><summary>Show answer</summary>

**Answer: A, D**

Temporary credentials and regular cleanup reduce risk. The other options are anti-patterns.

</details>

### C3-083 · direct · session 7

Which service records API calls made in your account, including who made them and when?

- **A.** IAM Access Analyzer
- **B.** AWS Config Rules only
- **C.** AWS CloudTrail
- **D.** Amazon CloudWatch Logs Insights

<details><summary>Show answer</summary>

**Answer: C**

CloudTrail records API activity across the account for auditing.

</details>

### C3-084 · direct · session 7

Do SCPs apply to the management account of an AWS Organization?

- **A.** No, SCPs don't restrict the management account
- **B.** Only if all features are enabled
- **C.** Yes, always
- **D.** Only to its root user

<details><summary>Show answer</summary>

**Answer: A**

SCPs affect member accounts only. That's one reason to keep workloads out of the management account.

</details>

### C3-085 · direct · session 7

Which AWS Organizations feature set must be enabled to use SCPs?

- **A.** Consolidated billing only
- **B.** IAM Identity Center only
- **C.** Billing alarms
- **D.** All features

<details><summary>Show answer</summary>

**Answer: D**

SCPs need the organisation to have 'all features' enabled, not just consolidated billing.

</details>

### C3-109 · direct · session 5

What does the Resource element in an IAM policy specify?

- **A.** The Region where the policy is stored
- **B.** The MFA device to use
- **C.** The ARN(s) of the AWS resources the statement applies to
- **D.** The user the policy is attached to

<details><summary>Show answer</summary>

**Answer: C**

Resource identifies objects such as arn:aws:s3:::bucket/* or a specific EC2 instance ARN.

</details>

## Medium

### C3-014 · calculation · session 5

A customer managed policy is edited six times after creation. How many versions can IAM keep at most, and what must happen before a new edit when the limit is reached?

- **A.** 1 version; edits overwrite
- **B.** 5 versions; delete a non-default version first
- **C.** Unlimited versions
- **D.** 10 versions; nothing

<details><summary>Show answer</summary>

**Answer: B**

Customer managed policies keep up to 5 versions. At the limit you must delete an old non-default version before saving a new one.

</details>

### C3-015 · tricky · session 5

A policy allows s3:ListBucket on arn:aws:s3:::reports/*. Users get Access Denied when listing the bucket. Why?

- **A.** S3 actions can't be used in IAM policies
- **B.** ListBucket applies to the bucket ARN arn:aws:s3:::reports, not the objects ARN
- **C.** The Effect must be Deny
- **D.** ListBucket requires a Condition

<details><summary>Show answer</summary>

**Answer: B**

Bucket-level actions (ListBucket) need the bucket ARN. Object-level actions (GetObject) need bucket/*.

</details>

### C3-016 · scenario · session 5

Several teams need the same custom permission set, and the security team wants to roll back if a change breaks something. Which policy type is BEST?

- **A.** Bucket ACL
- **B.** AWS managed policy
- **C.** Customer managed policy
- **D.** Inline policy on each user

<details><summary>Show answer</summary>

**Answer: C**

Customer managed policies are reusable across identities and versioned, so you can roll back to a previous default version.

</details>

### C3-017 · scenario · session 5

A contractor's IAM user must have a permission that must never be reused or attached to anyone else, and must disappear when the user is deleted. Which option fits?

- **A.** AWS managed policy
- **B.** Customer managed policy
- **C.** Group policy
- **D.** Inline policy on the contractor's user

<details><summary>Show answer</summary>

**Answer: D**

Inline policies keep a strict one-to-one relationship and are deleted with the identity.

</details>

### C3-018 · tricky · session 5

Can an IAM group be specified as the Principal in an S3 bucket policy?

- **A.** Yes, by its ARN
- **B.** Yes, but only for groups in the same account
- **C.** Only with a Condition key
- **D.** No, groups aren't principals; use users, roles or accounts

<details><summary>Show answer</summary>

**Answer: D**

Principals can be accounts, users, roles, federated users or services. Groups are only a way to attach policies.

</details>

### C3-019 · direct · session 5

Which statement about identity-based and resource-based policies is TRUE?

- **A.** Both types always include a Principal
- **B.** Identity-based policies attach to users, groups or roles; resource-based policies attach to resources and specify a Principal
- **C.** Resource-based policies can only be attached to IAM users
- **D.** Identity-based policies are only for EC2

<details><summary>Show answer</summary>

**Answer: B**

This difference is a frequent exam topic.

</details>

### C3-020 · scenario · session 5

A company requires every IAM user to use MFA before doing anything except managing their own MFA device. Which approach BEST enforces this?

- **A.** Set a password policy of 20 characters
- **B.** Enable MFA on the root user only
- **C.** Attach a policy that denies all actions except MFA self-management when aws:MultiFactorAuthPresent is false
- **D.** Use an SCP to require passwords

<details><summary>Show answer</summary>

**Answer: C**

A Deny statement with the condition aws:MultiFactorAuthPresent = false blocks actions until the user has signed in with MFA.

</details>

### C3-021 · direct · session 5

Which TWO elements are REQUIRED in every IAM policy statement? (Choose TWO.)

- **A.** Sid
- **B.** Condition
- **C.** Principal
- **D.** Effect
- **E.** Action (or NotAction)

<details><summary>Show answer</summary>

**Answer: D, E**

Each statement needs Effect and Action/NotAction (and a Resource for identity policies). Sid and Condition are optional; Principal is only for resource-based policies.

</details>

### C3-022 · scenario · session 5

An admin wants to test whether a user's policies allow ec2:StopInstances before attaching a new policy. Which IAM feature helps without making real API calls?

- **A.** Amazon Inspector
- **B.** AWS CloudTrail
- **C.** IAM policy simulator
- **D.** IAM credential report

<details><summary>Show answer</summary>

**Answer: C**

The policy simulator evaluates policies against chosen actions and resources and shows whether each is allowed or denied.

</details>

### C3-023 · calculation · session 5

A policy has two statements: one allows s3:* on arn:aws:s3:::data/*, the other denies s3:DeleteObject on arn:aws:s3:::data/*. How many of these three calls succeed: GetObject, PutObject, DeleteObject?

- **A.** 0
- **B.** 2
- **C.** 3
- **D.** 1

<details><summary>Show answer</summary>

**Answer: B**

GetObject and PutObject are allowed. DeleteObject is explicitly denied, and an explicit Deny overrides the Allow.

</details>

### C3-024 · scenario · session 5

An IAM user belongs to two groups. Group A allows s3:GetObject; group B allows ec2:DescribeInstances. Neither denies anything. What can the user do?

- **A.** Both s3:GetObject and ec2:DescribeInstances
- **B.** Nothing, because the groups conflict
- **C.** Only ec2:DescribeInstances (last group wins)
- **D.** Only s3:GetObject (first group wins)

<details><summary>Show answer</summary>

**Answer: A**

Permissions from all attached policies are combined. Without an explicit Deny, the user gets the union of the allows.

</details>

### C3-049 · scenario · session 6

An auditor in account B needs read-only access to resources in account A. What is the BEST approach?

- **A.** Create a role in account A that trusts account B, with read-only permissions; the auditor assumes it
- **B.** Copy the resources into account B
- **C.** Share account A's root credentials
- **D.** Create an IAM user in account A and email the password

<details><summary>Show answer</summary>

**Answer: A**

Cross-account roles avoid duplicate users and long-term credentials.

</details>

### C3-050 · scenario · session 6

A company has 5,000 employees in Microsoft Active Directory. They need AWS console access without creating 5,000 IAM users. What should be used?

- **A.** Create 5,000 IAM users
- **B.** Amazon Cognito user pools for employees
- **C.** One shared IAM user
- **D.** Federation through IAM Identity Center or SAML 2.0, mapping users to roles

<details><summary>Show answer</summary>

**Answer: D**

Workforce federation maps corporate identities to IAM roles. Cognito is aimed at customer-facing app users.

</details>

### C3-051 · tricky · session 6

A developer writes a role trust policy but forgets to attach any permissions policy. An EC2 instance assumes the role. What can the instance do?

- **A.** Everything, because a trust policy grants full access
- **B.** Read-only actions by default
- **C.** Only S3 actions
- **D.** Nothing with AWS APIs, because the role has no permissions

<details><summary>Show answer</summary>

**Answer: D**

The trust policy only controls who can assume the role. Without a permissions policy, every request is implicitly denied.

</details>

### C3-052 · scenario · session 6

Developers must be able to create IAM roles for their applications, but must not create roles with more permissions than they have themselves. What BEST enforces this?

- **A.** Require a permissions boundary on any role they create
- **B.** Give developers AdministratorAccess
- **C.** Remove all IAM permissions from developers
- **D.** Use an IAM password policy

<details><summary>Show answer</summary>

**Answer: A**

Permissions boundaries let you delegate role creation safely: roles created must carry a boundary that caps their power.

</details>

### C3-053 · direct · session 6

What is the default maximum duration of a session created by sts:AssumeRole, and what range can a role's maximum session duration be set to?

- **A.** Default 24 hours; up to 36 hours
- **B.** Default 12 hours; fixed
- **C.** Default 15 minutes; up to 1 hour
- **D.** Default 1 hour; configurable from 1 to 12 hours

<details><summary>Show answer</summary>

**Answer: D**

AssumeRole sessions default to 1 hour. A role's maximum session duration can be set between 1 and 12 hours (minimum request 15 minutes).

</details>

### C3-054 · scenario · session 6

An application on EC2 was using hard-coded access keys. The keys leaked on GitHub. What should the architect do to prevent this from happening again?

- **A.** Encrypt the keys in the code
- **B.** Rotate the keys monthly but keep them in code
- **C.** Remove the keys, deactivate and delete them, and attach an IAM role to the instance
- **D.** Move the keys to user data

<details><summary>Show answer</summary>

**Answer: C**

Roles remove the need for stored keys. Leaked keys must be deactivated immediately.

</details>

### C3-055 · scenario · session 6

An Amazon ECS task needs to read from DynamoDB. Which role should hold the DynamoDB permissions?

- **A.** The ECS task role
- **B.** The ECS service-linked role
- **C.** The EC2 instance profile of a different service
- **D.** The task execution role

<details><summary>Show answer</summary>

**Answer: A**

The task role is what the application code inside the container uses. The task execution role is for pulling images and writing logs.

</details>

### C3-056 · calculation · session 6

A role's maximum session duration is set to 4 hours. A user calls AssumeRole and requests DurationSeconds=21600. What happens?

- **A.** The session lasts 6 hours
- **B.** The session lasts 1 hour
- **C.** The call fails because 21,600 seconds (6 h) exceeds the role's 4-hour maximum
- **D.** The session is capped silently at 4 hours

<details><summary>Show answer</summary>

**Answer: C**

21,600 s = 6 hours. Requesting more than the role's maximum session duration returns an error.

</details>

### C3-057 · direct · session 6

Which TWO are valid principals in a role trust policy? (Choose TWO.)

- **A.** A security group
- **B.** An AWS service such as ec2.amazonaws.com
- **C.** Another AWS account
- **D.** A VPC
- **E.** An IAM group

<details><summary>Show answer</summary>

**Answer: B, C**

Trust policies can trust services, accounts, specific users/roles and federated identity providers, but not groups, SGs or VPCs.

</details>

### C3-058 · tricky · session 6

A user has an identity policy allowing s3:* and a permissions boundary allowing only s3:GetObject. What can the user do in S3?

- **A.** Nothing
- **B.** Only s3:GetObject
- **C.** All S3 actions except GetObject
- **D.** All S3 actions

<details><summary>Show answer</summary>

**Answer: B**

Effective permissions are where the identity policy and the boundary overlap: s3:* ∩ s3:GetObject = GetObject.

</details>

### C3-072 · tricky · session 6

An exam option says: 'Store the IAM user's access keys in the AMI so every new instance has credentials.' Which statement BEST explains why this is wrong?

- **A.** Long-term keys baked into AMIs can leak and don't rotate; use an instance profile role instead
- **B.** Access keys only work in us-east-1
- **C.** Instance profiles are deprecated
- **D.** AMIs can't store files

<details><summary>Show answer</summary>

**Answer: A**

Any option that stores long-term keys on instances, in code or in AMIs is a security anti-pattern.

</details>

### C3-086 · scenario · session 7

A security team must stop every account in the 'Production' OU, including administrators, from disabling CloudTrail. What is the BEST solution?

- **A.** Attach a Deny IAM policy to every admin user in every account
- **B.** Use IAM Access Analyzer
- **C.** Enable MFA for all administrators
- **D.** Attach an SCP to the Production OU that denies cloudtrail:StopLogging and cloudtrail:DeleteTrail

<details><summary>Show answer</summary>

**Answer: D**

One SCP on the OU applies to every principal in all its member accounts, including root and administrators.

</details>

### C3-087 · scenario · session 7

A company must make sure no resources are launched outside eu-west-1 and eu-central-1 in any member account. What should they use?

- **A.** An SCP denying actions when aws:RequestedRegion is not one of the two Regions (exempting global services)
- **B.** A permissions boundary on every user
- **C.** AWS Budgets per Region
- **D.** Separate IAM password policies per Region

<details><summary>Show answer</summary>

**Answer: A**

Region restriction SCPs use aws:RequestedRegion. Global services such as IAM, CloudFront and Route 53 must be excluded or they break.

</details>

### C3-088 · tricky · session 7

An SCP on an OU allows only s3:* and ec2:*. An IAM user in that OU has AdministratorAccess. Can the user create a DynamoDB table?

- **A.** Only from the console
- **B.** Yes, AdministratorAccess overrides SCPs
- **C.** Yes, DynamoDB is a global service
- **D.** No, the SCP caps permissions to S3 and EC2

<details><summary>Show answer</summary>

**Answer: D**

Effective permissions are the overlap of the SCP and the IAM policies. DynamoDB isn't allowed by the SCP.

</details>

### C3-089 · scenario · session 7

An admin needs to find IAM users who have console passwords but no MFA, across one account, and export the result as a spreadsheet. Which tool is BEST?

- **A.** IAM policy simulator
- **B.** CloudTrail event history
- **C.** Access Advisor
- **D.** IAM credential report

<details><summary>Show answer</summary>

**Answer: D**

The credential report is a CSV with columns for password_enabled and mfa_active.

</details>

### C3-090 · scenario · session 7

A role has the policy AmazonS3FullAccess but Access Advisor shows it has only used S3 GetObject and PutObject in 90 days. What should the architect do to follow least privilege?

- **A.** Leave it, because the role works
- **B.** Add AdministratorAccess for flexibility
- **C.** Delete the role
- **D.** Replace the policy with a custom policy allowing only the used actions (Access Analyzer can generate one from CloudTrail)

<details><summary>Show answer</summary>

**Answer: D**

Use last-accessed data and Access Analyzer policy generation to narrow permissions to what's actually used.

</details>

### C3-091 · direct · session 7

Which TWO are capabilities of IAM Access Analyzer? (Choose TWO.)

- **A.** Identify resources shared with external principals
- **B.** Generate billing alerts
- **C.** Encrypt S3 objects
- **D.** Patch EC2 operating systems
- **E.** Validate policies against IAM grammar and best practices

<details><summary>Show answer</summary>

**Answer: A, E**

Access Analyzer covers external and unused access findings, policy validation and policy generation.

</details>

### C3-092 · tricky · session 7

An SCP denies ec2:TerminateInstances for an OU. Does it affect service-linked roles that AWS services use in those accounts?

- **A.** Yes, all principals including service-linked roles
- **B.** Only if the role is used by Auto Scaling
- **C.** Only in the management account
- **D.** No, SCPs don't restrict service-linked roles

<details><summary>Show answer</summary>

**Answer: D**

SCPs don't apply to service-linked roles, so AWS services can keep working.

</details>

### C3-093 · calculation · session 7

An organisation has 4 member accounts spending $3,000, $2,000, $4,000 and $1,000 per month on the same service. With consolidated billing, the service's price drops after $8,000 of combined monthly use. Which statement is correct?

- **A.** No account crosses $8,000, so no discount applies
- **B.** Combined spend of $10,000 crosses the $8,000 tier, so the organisation gets the discounted rate on usage above the tier
- **C.** Only the $4,000 account gets the discount
- **D.** Consolidated billing prevents tiered pricing

<details><summary>Show answer</summary>

**Answer: B**

Consolidated billing aggregates usage across accounts, so the $10,000 combined total reaches the volume tier that no single account reaches alone.

</details>

### C3-094 · scenario · session 7

An access key for a CI/CD IAM user must be rotated without downtime. What is the correct sequence?

- **A.** Deactivate the user, then create a new user
- **B.** Rotate the root access key
- **C.** Delete the old key, then create a new key
- **D.** Create a second key, update the pipeline, confirm it works, deactivate the old key, then delete it

<details><summary>Show answer</summary>

**Answer: D**

Having two keys allows overlap. Deactivate before deleting so you can roll back if something still uses the old key.

</details>

### C3-095 · scenario · session 7

A company wants new accounts automatically placed under baseline guardrails such as SCPs and logging when created. Which service BEST provides this multi-account landing zone?

- **A.** AWS Control Tower
- **B.** AWS Artifact
- **C.** IAM credential report
- **D.** Amazon Inspector

<details><summary>Show answer</summary>

**Answer: A**

Control Tower sets up a well-architected multi-account environment on Organizations with preconfigured guardrails.

</details>

### C3-108 · tricky · session 7

An SCP denies 'iam:*' for an OU. Can administrators in those accounts still create IAM roles?

- **A.** Only from the CLI
- **B.** No, all IAM actions are denied by the SCP
- **C.** Yes, because AdministratorAccess overrides it
- **D.** Yes, roles are exempt from SCPs

<details><summary>Show answer</summary>

**Answer: B**

SCP Denies apply to all principals in member accounts, including administrators.

</details>

### C3-110 · scenario · session 5

A support team needs read-only access to all services. The company wants the least effort to maintain the policy as AWS launches new services. Which option is BEST?

- **A.** Attach the AWS managed ReadOnlyAccess policy to a support group
- **B.** Attach inline policies to each user
- **C.** Give AdministratorAccess with MFA
- **D.** Write a customer managed policy listing every Describe/Get/List action

<details><summary>Show answer</summary>

**Answer: A**

AWS managed job-function policies are updated by AWS as new services launch, so there's no maintenance.

</details>

### C3-111 · tricky · session 5

Which statement about IAM users and the root user is TRUE?

- **A.** A new IAM user has no permissions until a policy grants them
- **B.** IAM users can't have MFA
- **C.** IAM users inherit root permissions
- **D.** A new IAM user has read-only access by default

<details><summary>Show answer</summary>

**Answer: A**

IAM is deny-by-default: new users can do nothing until permissions are attached.

</details>

### C3-113 · scenario · session 6

A company uses an EC2 fleet that must call S3 and DynamoDB. Today each instance stores the same access key. Which change improves security the MOST with the least code change?

- **A.** Attach an IAM role with S3 and DynamoDB permissions through an instance profile, and let the SDK pick up the credentials
- **B.** Encrypt the keys with KMS
- **C.** Rotate the keys every 30 days
- **D.** Move the keys to Secrets Manager and keep using the same IAM user

<details><summary>Show answer</summary>

**Answer: A**

SDKs automatically use instance role credentials, so removing stored keys usually needs no code change.

</details>

### C3-114 · direct · session 6

Which identity source does Amazon Cognito user pools provide?

- **A.** EC2 key pairs
- **B.** Service control policies
- **C.** A user directory for sign-up and sign-in to your applications
- **D.** AWS account single sign-on for employees

<details><summary>Show answer</summary>

**Answer: C**

User pools are a customer identity directory. Identity pools exchange tokens for AWS credentials.

</details>

### C3-117 · scenario · session 7

After a reorganisation, many roles keep permissions for services they no longer use. The security team wants to remove unused permissions with evidence. Which TWO tools help MOST? (Choose TWO.)

- **A.** AWS Outposts
- **B.** AWS Budgets
- **C.** Amazon CloudFront
- **D.** Access Advisor (last accessed data)
- **E.** IAM Access Analyzer unused access findings

<details><summary>Show answer</summary>

**Answer: D, E**

Both show which permissions and services haven't been used, so they can be removed safely.

</details>

### C3-118 · direct · session 7

Which statement about the management account in AWS Organizations is a best practice?

- **A.** Use it only for organisation administration and billing, not for workloads
- **B.** Run production workloads in it so SCPs protect them
- **C.** Disable CloudTrail in it
- **D.** Share its root user with every team

<details><summary>Show answer</summary>

**Answer: A**

SCPs don't protect the management account, so keep workloads out of it and limit who can access it.

</details>

### C3-119 · calculation · session 7

A company rotates access keys every 90 days. A key was created on 1 January. Using 2 keys with a 7-day overlap, by what date must the new key be created to finish rotation by day 90 (31 March in a non-leap year)?

- **A.** 7 April
- **B.** 31 March
- **C.** 24 March
- **D.** 1 March

<details><summary>Show answer</summary>

**Answer: C**

Day 90 is 31 March. Creating the new key 7 days earlier (24 March) lets apps switch over before the old key is deactivated on 31 March.

</details>

## Hard

### C3-025 · tricky · session 5

An identity policy allows s3:GetObject on arn:aws:s3:::finance/* with Condition IpAddress aws:SourceIp 10.0.0.0/16. A user calls GetObject from their home IP 203.0.113.5. What happens?

- **A.** Access is allowed because the action matches
- **B.** The request is redirected to a VPC endpoint
- **C.** Access is denied (implicit deny) because the condition isn't met
- **D.** Access is allowed but logged as a warning

<details><summary>Show answer</summary>

**Answer: C**

If a condition evaluates to false, the Allow doesn't apply. With no other allow, the request is implicitly denied.

</details>

### C3-026 · scenario · session 5

A bucket policy grants account 222222222222 s3:GetObject on a bucket in account 111111111111. A user in account 222222222222 has NO IAM policy allowing S3. Can the user read objects?

- **A.** Only the root user of 222222222222 can
- **B.** Yes, the bucket policy is enough
- **C.** No, in cross-account access both the resource policy and the caller's identity policy must allow
- **D.** Yes, if the bucket is in the same Region

<details><summary>Show answer</summary>

**Answer: C**

Granting to the account delegates access to it. The account's admins must still give their users permission with an identity policy.

</details>

### C3-027 · scenario · session 5

A developer has an identity policy allowing s3:* on all resources. The bucket policy for bucket 'hr' explicitly denies s3:GetObject to everyone except the HR role. The developer is in the same account. Can the developer read objects in 'hr'?

- **A.** Only if versioning is enabled
- **B.** Yes, s3:* overrides the bucket policy
- **C.** No, the explicit Deny in the bucket policy wins
- **D.** Yes, same-account users bypass bucket policies

<details><summary>Show answer</summary>

**Answer: C**

An explicit Deny in any applicable policy overrides every Allow.

</details>

### C3-028 · direct · session 5

Which TWO statements about AWS managed and customer managed policies are TRUE? (Choose TWO.)

- **A.** You can't edit an AWS managed policy, but you can copy it into a customer managed policy
- **B.** Customer managed policies can be attached to many users, groups and roles
- **C.** Inline policies support versioning with rollback
- **D.** Customer managed policies can only be attached to one identity
- **E.** AWS managed policies are deleted when the user is deleted

<details><summary>Show answer</summary>

**Answer: A, B**

AWS managed policies are read-only. Customer managed policies are reusable and versioned; inline policies are neither.

</details>

### C3-029 · tricky · session 5

A policy uses "NotAction": "iam:*" with Effect Allow on Resource "*". What does this grant?

- **A.** Every action in every service EXCEPT IAM actions
- **B.** Only read actions
- **C.** Only IAM actions
- **D.** No actions

<details><summary>Show answer</summary>

**Answer: A**

NotAction with Allow grants everything not listed. It's a common way to say 'everything but IAM', as in PowerUserAccess.

</details>

### C3-030 · scenario · session 5

Security wants every S3 call by a group of analysts to be allowed only if the request comes through the company's VPC endpoint vpce-1a2b3c. Where and how should this be enforced MOST reliably?

- **A.** A bucket policy that denies requests where aws:SourceVpce is not vpce-1a2b3c
- **B.** A security group on the analysts' laptops
- **C.** An IAM password policy
- **D.** An inline policy with an Allow for s3:* only

<details><summary>Show answer</summary>

**Answer: A**

A Deny with the condition aws:SourceVpce on the bucket ensures that no access path except the endpoint works, whatever identity policies allow.

</details>

### C3-031 · calculation · session 5

An account has 30 IAM users in 3 groups (10 each). Each group needs 4 permissions. Option 1: attach 4 policies directly to each user. Option 2: attach 4 policies to each group. How many policy attachments does each option need?

- **A.** Option 1: 120; Option 2: 12
- **B.** Option 1: 30; Option 2: 3
- **C.** Option 1: 40; Option 2: 4
- **D.** Option 1: 120; Option 2: 4

<details><summary>Show answer</summary>

**Answer: A**

Users: 30 × 4 = 120 attachments. Groups: 3 × 4 = 12. Groups cut management effort a lot.

</details>

### C3-032 · tricky · session 5

Which statement about the root user is TRUE?

- **A.** The root user can be deleted after creating an admin
- **B.** IAM policies can't restrict the root user of a standalone account
- **C.** Root is subject to permissions boundaries
- **D.** Root can be added to an IAM group

<details><summary>Show answer</summary>

**Answer: B**

Root has unrestricted access that IAM can't limit. Only SCPs in AWS Organizations can restrict a member account's root user.

</details>

### C3-033 · scenario · session 5

A team wants interns to use a predefined AWS policy for read-only access, but wants to remove one sensitive service from it. What is the BEST approach?

- **A.** Attach ReadOnlyAccess plus a separate policy that denies the sensitive service
- **B.** Give interns root access with MFA
- **C.** Attach AdministratorAccess with a password policy
- **D.** Edit the AWS managed ReadOnlyAccess policy

<details><summary>Show answer</summary>

**Answer: A**

AWS managed policies can't be edited. Adding an explicit Deny (or using a customer managed copy) removes the service.

</details>

### C3-034 · direct · session 5

Which TWO Condition keys are commonly used to require secure access? (Choose TWO.)

- **A.** aws:RequestedRegionCount
- **B.** aws:MultiFactorAuthPresent
- **C.** aws:SecureTransport
- **D.** aws:InstanceSize
- **E.** aws:BucketColor

<details><summary>Show answer</summary>

**Answer: B, C**

aws:MultiFactorAuthPresent checks for MFA; aws:SecureTransport checks for HTTPS. The other keys don't exist.

</details>

### C3-035 · scenario · session 5

An admin created a user and attached an Allow for ec2:* but the user still can't launch instances. The account is in AWS Organizations, and its OU has an SCP that allows only s3:* and iam:*. Why can't the user launch instances?

- **A.** IAM needs to propagate for 24 hours
- **B.** EC2 requires the root user
- **C.** The user needs an inline policy instead
- **D.** The SCP doesn't allow EC2, so the effective permissions exclude it

<details><summary>Show answer</summary>

**Answer: D**

Effective permissions are the intersection of the SCP and identity policies. If the SCP doesn't allow EC2, no IAM policy can grant it.

</details>

### C3-059 · tricky · session 6

A user's permissions boundary allows ec2:* and s3:*. Their identity policy allows only dynamodb:*. What can the user do?

- **A.** EC2, S3 and DynamoDB
- **B.** Nothing
- **C.** Only DynamoDB
- **D.** Only EC2 and S3

<details><summary>Show answer</summary>

**Answer: B**

A boundary grants nothing; it only limits. DynamoDB is outside the boundary, and EC2/S3 aren't allowed by the identity policy. The overlap is empty.

</details>

### C3-060 · scenario · session 6

Account A (prod) has an S3 bucket. A role in account B (dev) needs to read it. The bucket policy in A allows the role's ARN to call s3:GetObject. The role in B has no S3 permissions in its identity policy. Can the role read the objects?

- **A.** No, cross-account access needs an Allow in both the bucket policy and the role's identity policy
- **B.** Yes, the bucket policy alone is enough
- **C.** Yes, because roles bypass bucket policies
- **D.** Only through an SCP

<details><summary>Show answer</summary>

**Answer: A**

For cross-account access, the resource policy (in A) and the principal's identity policy (in B) must both allow the action.

</details>

### C3-061 · scenario · session 6

A web app with 2 million customers must let each signed-in customer upload only to their own folder in an S3 bucket. Which design is BEST?

- **A.** Create one IAM user per customer
- **B.** Share one IAM user's keys in the mobile app
- **C.** Cognito identity pools with an IAM role whose policy uses the ${cognito-identity.amazonaws.com:sub} variable in the resource path
- **D.** Make the bucket public-write

<details><summary>Show answer</summary>

**Answer: C**

Cognito gives temporary credentials per user. Policy variables restrict each identity to its own prefix. IAM users don't scale to millions and embedded keys are insecure.

</details>

### C3-062 · tricky · session 6

An SCP allows ec2:*. A permissions boundary allows ec2:Describe*. The identity policy allows ec2:* and explicitly denies ec2:DescribeImages. Which call succeeds?

- **A.** ec2:DescribeImages
- **B.** ec2:TerminateInstances
- **C.** ec2:DescribeInstances
- **D.** ec2:RunInstances

<details><summary>Show answer</summary>

**Answer: C**

RunInstances and TerminateInstances fall outside the boundary. DescribeImages is explicitly denied. Only DescribeInstances is allowed by all three layers.

</details>

### C3-063 · scenario · session 6

A third-party SaaS vendor needs to assume a role in your account. You worry that another of the vendor's customers could trick the vendor into accessing your account (the 'confused deputy' problem). What should you add to the trust policy?

- **A.** An IP-based Deny for all of the vendor's IPs
- **B.** A Condition requiring a unique sts:ExternalId agreed with the vendor
- **C.** MFA for the vendor's root user
- **D.** A permissions boundary on your root user

<details><summary>Show answer</summary>

**Answer: B**

An external ID in the trust policy condition makes sure the vendor assumes your role only on your behalf.

</details>

### C3-064 · direct · session 6

Which TWO statements about instance metadata and roles are TRUE? (Choose TWO.)

- **A.** Instance profiles can hold multiple roles at once
- **B.** IMDSv2 uses session tokens to help protect against SSRF attacks
- **C.** Role credentials obtained from metadata never expire
- **D.** Metadata is reachable from the internet
- **E.** Applications on EC2 can get role credentials from the instance metadata service

<details><summary>Show answer</summary>

**Answer: B, E**

Role credentials are temporary and rotated automatically. IMDSv2 needs a session token, and metadata is only reachable from the instance.

</details>

### C3-065 · scenario · session 6

Employees use Okta (SAML 2.0) and need access to 30 AWS accounts with different permission levels. The company wants central management of who gets which permissions in which account. Which is BEST?

- **A.** IAM Identity Center connected to Okta, with permission sets assigned per account
- **B.** IAM users in a central account with long-term keys
- **C.** A SAML provider and roles created by hand in each of the 30 accounts
- **D.** Cognito user pools

<details><summary>Show answer</summary>

**Answer: A**

Identity Center centralises workforce access across an organisation's accounts with permission sets, connected to an external IdP.

</details>

### C3-066 · tricky · session 6

An S3 bucket policy (same account) allows user Bob s3:GetObject. Bob's identity policy contains no S3 permissions. No Deny exists anywhere. Can Bob read objects?

- **A.** No, both policies must allow
- **B.** No, bucket policies only apply cross-account
- **C.** Yes, within the same account an Allow in either the identity or the resource policy is enough
- **D.** Only with MFA

<details><summary>Show answer</summary>

**Answer: C**

In the same account, an Allow in the resource-based policy alone grants access. Cross-account access needs both sides.

</details>

### C3-067 · scenario · session 6

A Lambda function in account A needs to put objects into a bucket in account B, and the objects must be owned by account B. Which approach is BEST today?

- **A.** Give the Lambda execution role in A an inline policy only
- **B.** Have the function assume a role in account B that has s3:PutObject permission
- **C.** Make the bucket public-write
- **D.** Use account B's root access keys in the function

<details><summary>Show answer</summary>

**Answer: B**

Assuming a role in B means objects are written by B's principal. Alternatively, Object Ownership 'bucket owner enforced' with a bucket policy also works. Public write and root keys are insecure.

</details>

### C3-068 · calculation · session 6

A batch job runs for 9 hours and uses AssumeRole credentials. The role's maximum session duration is 12 hours and the job requests DurationSeconds=28800. Will the credentials last the whole job?

- **A.** No, 28,800 s is 8 hours; the job must refresh credentials or request 9+ hours
- **B.** Yes, sessions always last 12 hours
- **C.** Yes, credentials last until the job finishes
- **D.** No, AssumeRole sessions last at most 1 hour

<details><summary>Show answer</summary>

**Answer: A**

28,800 ÷ 3,600 = 8 hours, shorter than the 9-hour job. The job should request ≥ 32,400 s (within the 12-hour maximum) or refresh credentials.

</details>

### C3-069 · tricky · session 6

Which is the correct order of IAM policy evaluation logic?

- **A.** Evaluate only resource-based policies
- **B.** Check for explicit Deny → check that SCPs, boundaries and session policies allow → check for an explicit Allow → otherwise implicit deny
- **C.** Check for Allow first → then Deny → then default allow
- **D.** Evaluate only the most recently attached policy

<details><summary>Show answer</summary>

**Answer: B**

Deny beats Allow beats nothing: an explicit Deny ends the evaluation; every guardrail must allow; then an explicit Allow is needed.

</details>

### C3-070 · scenario · session 6

An application on EC2 occasionally fails with ExpiredToken errors when calling DynamoDB after running for many hours. It reads credentials once at startup from instance metadata and caches them forever. What is the BEST fix?

- **A.** Switch to IAM user access keys
- **B.** Use the AWS SDK's default credential provider, which refreshes role credentials automatically
- **C.** Increase the instance size
- **D.** Attach a second instance profile

<details><summary>Show answer</summary>

**Answer: B**

Instance role credentials rotate. SDK credential providers refresh them before expiry; caching them forever causes ExpiredToken errors.

</details>

### C3-071 · scenario · session 6

Developers can create IAM roles if the roles have the boundary 'DevBoundary'. A developer tries to remove the boundary from a role they created. How do you prevent this?

- **A.** Enable MFA on the root user
- **B.** Deny iam:DeleteRolePermissionsBoundary and iam:PutRolePermissionsBoundary unless the boundary is DevBoundary in the developers' policy
- **C.** Add the developers to a group with ReadOnlyAccess
- **D.** Use a password policy

<details><summary>Show answer</summary>

**Answer: B**

A safe delegation pattern also denies changing or removing the boundary, so developers can't escalate their privileges.

</details>

### C3-096 · scenario · session 7

A company must prevent every member account's root user from making any API calls, except in an emergency approved by security. Which approach BEST meets this?

- **A.** Use permissions boundaries on root
- **B.** Attach a Deny IAM policy to the root user
- **C.** Delete the root user in every account
- **D.** Apply an SCP that denies all actions when the principal is the root user (aws:PrincipalArn matches root), removing it during approved emergencies

<details><summary>Show answer</summary>

**Answer: D**

SCPs are the only policy type that can restrict a member account's root user. Root can't be deleted, and IAM policies can't be attached to root.

</details>

### C3-097 · tricky · session 7

An SCP attached to the organisation root allows '*'. An SCP on OU 'Dev' denies s3:DeleteBucket. An account in Dev has an IAM user with AdministratorAccess. Which statement is TRUE?

- **A.** The user can do everything except s3:DeleteBucket
- **B.** The user can do nothing because two SCPs conflict
- **C.** The user can delete buckets because the root SCP allows everything
- **D.** Only the management account is affected

<details><summary>Show answer</summary>

**Answer: A**

SCPs at each level filter permissions. The explicit Deny at the OU removes DeleteBucket; everything else stays allowed by both.

</details>

### C3-098 · scenario · session 7

An auditor reports that an S3 bucket allows access from an account outside the organisation. The team needs to find ALL such resources (buckets, KMS keys, IAM roles, SQS queues) across the organisation continuously. Which is BEST?

- **A.** Enable IAM Access Analyzer with the organisation as the zone of trust
- **B.** Enable consolidated billing
- **C.** Check each bucket policy by hand
- **D.** Run the IAM credential report weekly

<details><summary>Show answer</summary>

**Answer: A**

Access Analyzer with an organisation zone of trust flags any resource shared outside the organisation, continuously.

</details>

### C3-099 · tricky · session 7

An SCP on an OU contains only: Effect Deny, Action ec2:*, Condition StringNotEquals ec2:InstanceType [t3.micro, t3.small]. The default FullAWSAccess SCP is also attached. An admin tries to launch an m5.large. What happens?

- **A.** Allowed only in the management account
- **B.** Allowed if the user has MFA
- **C.** Allowed, because FullAWSAccess allows everything
- **D.** Denied, because the instance type isn't in the allowed list

<details><summary>Show answer</summary>

**Answer: D**

The explicit Deny in the SCP applies to any EC2 action whose instance type isn't t3.micro or t3.small. Deny beats Allow.

</details>

### C3-100 · direct · session 7

Which TWO statements about AWS Organizations are TRUE? (Choose TWO.)

- **A.** SCPs grant permissions to member accounts
- **B.** SCPs apply to the management account
- **C.** SCPs can restrict the root user of member accounts
- **D.** Reserved Instance and Savings Plans discounts can be shared across accounts with consolidated billing
- **E.** An account can belong to two organisations at once

<details><summary>Show answer</summary>

**Answer: C, D**

SCPs cap member accounts, including root, and consolidated billing shares commitment discounts. SCPs never grant, never affect the management account, and accounts belong to only one organisation.

</details>

### C3-101 · scenario · session 7

A developer's laptop was stolen. It held long-term access keys for their IAM user. What should the security team do FIRST?

- **A.** Deactivate the access keys immediately, then review CloudTrail for misuse
- **B.** Rotate the account password policy
- **C.** Enable MFA on the root user
- **D.** Delete the developer's IAM user and wait

<details><summary>Show answer</summary>

**Answer: A**

Contain the risk first by deactivating the compromised keys, then investigate activity in CloudTrail.

</details>

### C3-102 · scenario · session 7

A company has 200 accounts and wants each team to manage IAM in its own account while the central security team keeps a few non-negotiable rules (no leaving approved Regions, no disabling GuardDuty). Which design is BEST?

- **A.** A shared admin IAM user across all accounts
- **B.** One account with 200 IAM groups
- **C.** Permissions boundaries managed by hand in each account
- **D.** AWS Organizations with SCPs on OUs for the central rules, and team-managed IAM inside each account

<details><summary>Show answer</summary>

**Answer: D**

SCPs give central guardrails that account admins can't override, while teams keep day-to-day IAM autonomy.

</details>

### C3-103 · calculation · session 7

An IAM credential report shows 50 users: 35 have MFA, 10 have access keys older than 90 days, and 4 of those 10 also lack MFA. How many users have at least one problem (no MFA or an old key)?

- **A.** 15
- **B.** 21
- **C.** 19
- **D.** 25

<details><summary>Show answer</summary>

**Answer: B**

No MFA = 50 − 35 = 15. Old keys = 10. The overlap (both problems) = 4. Users with at least one problem = 15 + 10 − 4 = 21.

</details>

### C3-104 · tricky · session 7

A team says: 'We'll use an SCP to give the Dev OU access to DynamoDB.' Why won't this work on its own?

- **A.** SCPs don't grant permissions; IAM policies in the accounts must allow DynamoDB
- **B.** DynamoDB isn't supported by SCPs
- **C.** SCPs can only be attached to the management account
- **D.** SCPs need MFA to work

<details><summary>Show answer</summary>

**Answer: A**

An SCP that allows DynamoDB only makes it AVAILABLE. Users still need IAM policies granting it.

</details>

### C3-105 · scenario · session 7

In the IAM lab, user-2 belongs to EC2-Support with AmazonEC2ReadOnlyAccess. User-2 can view instances but gets an error when clicking 'Stop instance'. Which change lets user-2 stop instances while following least privilege?

- **A.** Add a policy allowing only ec2:StopInstances (and StartInstances if needed) to user-2's group
- **B.** Move user-2 to the S3-Support group
- **C.** Give user-2 root credentials
- **D.** Attach AdministratorAccess to user-2

<details><summary>Show answer</summary>

**Answer: A**

Grant just the missing actions, not broad admin rights.

</details>

### C3-106 · scenario · session 7

A company wants to block creation of IAM users with long-term access keys in all member accounts and push everyone to IAM Identity Center. What is the MOST effective control?

- **A.** An SCP denying iam:CreateAccessKey (and optionally iam:CreateUser) in member accounts
- **B.** A password policy requiring 20 characters
- **C.** A CloudWatch alarm on new users
- **D.** An AWS Budget

<details><summary>Show answer</summary>

**Answer: A**

Preventive SCPs stop the action across all accounts. Alarms only detect it after the fact.

</details>

### C3-107 · direct · session 7

Which TWO statements about the IAM credential report and Access Advisor are TRUE? (Choose TWO.)

- **A.** Access Advisor helps identify unused services for an identity
- **B.** The credential report covers all accounts in the organisation automatically
- **C.** The credential report shows which S3 buckets are public
- **D.** Access Advisor rotates keys automatically
- **E.** The credential report covers all IAM users in the account

<details><summary>Show answer</summary>

**Answer: A, E**

The credential report is per account and user-focused. Access Advisor shows service last-accessed data. Neither rotates keys or reports bucket exposure.

</details>

### C3-112 · scenario · session 5

A bucket policy contains: Deny s3:PutObject when the s3:x-amz-server-side-encryption header is not 'aws:kms'. A user with s3:* uploads a file without any encryption header. Assuming default bucket encryption is SSE-S3, what happens?

- **A.** The upload succeeds and uses SSE-KMS
- **B.** The upload is denied, because the request lacks the required header
- **C.** The upload is quarantined
- **D.** The upload succeeds and uses SSE-S3

<details><summary>Show answer</summary>

**Answer: B**

Policy conditions are checked against the request itself. Without the header, the Deny condition matches. Default encryption doesn't change what's in the request.

</details>

### C3-115 · tricky · session 6

A role in account A trusts account B ('Principal': {'AWS': 'arn:aws:iam::B:root'}). Which users in account B can assume the role?

- **A.** Only the root user of account B
- **B.** Only principals in B whose own IAM policies allow sts:AssumeRole on that role
- **C.** No one, because :root means root only
- **D.** Every user in account B automatically

<details><summary>Show answer</summary>

**Answer: B**

Trusting the account delegates the decision to B's administrators: users in B also need permission to call AssumeRole on the role.

</details>

### C3-116 · scenario · session 6

A security engineer wants to make sure any session created by assuming 'AdminRole' always had MFA. Where should this be enforced?

- **A.** In the permissions policy of AdminRole with a Deny on sts:*
- **B.** In AdminRole's trust policy, with a Condition requiring aws:MultiFactorAuthPresent = true
- **C.** In an S3 bucket policy
- **D.** In the account password policy

<details><summary>Show answer</summary>

**Answer: B**

The trust policy controls who may assume the role and under what conditions, such as requiring MFA.

</details>

### C3-120 · scenario · session 7

An organisation wants to prevent anyone in member accounts from making S3 buckets public, even administrators, and also prevent them from turning off account-level S3 Block Public Access. Which combination is BEST?

- **A.** Use IAM password policies
- **B.** Use AWS Budgets alerts
- **C.** Enable S3 Block Public Access at account level and use an SCP to deny s3:PutAccountPublicAccessBlock
- **D.** Use bucket policies in every bucket

<details><summary>Show answer</summary>

**Answer: C**

Account-level Block Public Access prevents public buckets, and the SCP stops admins from switching it off.

</details>
