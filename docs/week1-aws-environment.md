# Week 1: AWS Academy Environment & Foundation Verification

## 1. AWS Account & Lab Environment Details

- **Lab Type:** AWS Academy Learner Lab (`ALLv2EN-US-LTI13-197937` / VocLabs)
- **AWS Account ID:** `891376958469`
- **Assumed Role / Principal:** `arn:aws:sts::891376958469:assumed-role/voclabs/user5769317=24110078@student.hcmute.edu.vn`
- **IAM Role:** `LabRole` (`arn:aws:iam::891376958469:role/LabRole`)
- **Selected Region:** `us-east-1`
- **AWS CLI Verification:** Verified (`aws-cli/2.43.7`, Python `3.14.10`, Windows 11, credentials loaded via environment variables).

## 2. Service Access & Permission Check (`us-east-1`)

| Service | CLI Command Tested | Result on Learner Lab (`891376958469`) | Notes |
|---|---|---|---|
| IAM (`LabRole`) | `aws iam get-role --role-name LabRole` | Allowed | Returned `LabRole` ARN cleanly |
| Amazon S3 | `aws s3 ls`, `create-bucket`, `put/get-bucket-tagging`, `delete-bucket` | Allowed | Verified bucket creation, tagging, tag inspection, and cleanup |
| AWS Lambda | `aws lambda list-functions --max-items 5` | Allowed | Listed existing lab functions without `AccessDenied` |
| Amazon API Gateway | `aws apigateway get-rest-apis` | Allowed | Returned `{"items": []}` cleanly |
| Amazon DynamoDB | `aws dynamodb list-tables` | Allowed | Returned `{"TableNames": []}` cleanly |
| Amazon CloudWatch | `aws cloudwatch describe-alarms --max-records 5` | Allowed | Returned empty alarms structure cleanly |
| Amazon SNS | `aws sns list-topics` | Allowed | Listed existing topic `arn:aws:sns:us-east-1:891376958469:RedshiftSNS` |

## 3. Environment Constraints, SCP Notes & Testing Evidence

- **Earlier Misconfiguration / Restricted Session Note:** Earlier CLI checks on account `477020725892` encountered `AccessDenied` with an explicit deny in Service Control Policy (`p-32kt3y81`) on operations such as `s3:ListAllMyBuckets` and `dynamodb:ListTables`. After switching to the active AWS Academy Learner Lab session (`891376958469`), read and S3 test operations succeeded without SCP blocks.
- **Guardrails:** Always use `LabRole` and `us-east-1`; do not create unauthorized IAM users/roles or attempt to bypass SCP/lab restrictions; apply standard tags (`Project: Course-Document-QA-Chatbot`, `Owner: Bao-24110078`, `Environment: dev`, `Week: 1`) where supported; clean up temporary/test resources to stay within lab budget.
- **Evidence:** CLI outputs captured during verification (`aws --version`, `aws configure list`, `aws sts get-caller-identity`, `aws iam get-role`, service listing commands, and temporary S3 bucket create/tag/get-tag/delete cycle).

## 4. Shared Alignment Checklist (Both Team Members)

- [x] Architecture and TF-IDF FAQ chatbot scope (no external LLM/embedding APIs) reviewed against course requirements.
- [x] Resource naming, tags (`Project`, `Owner`, `Environment`, `Week`), and region (`us-east-1`) aligned.
- [ ] GitHub repository, branch (`feat/bao-cloud`), and required Week 1 files verified and pushed.
- [ ] Week 2 implementation plan (TF-IDF search engine + core AWS resources) aligned.
- [ ] Weekly work hours (at least 8 hours per member) logged.