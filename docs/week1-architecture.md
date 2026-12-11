# Week 1: System Architecture & Cloud Foundation

## 1. Project Overview

**Project Name:** Course-Document Q&A Chatbot Using Lambda and an S3 Knowledge Base

**Objective:** Build a serverless FAQ chatbot that answers course-related questions using a TF-IDF-based search algorithm. The system retrieves the most relevant FAQ entries, evaluates answer confidence, and returns an answer or an appropriate rejection message.

The system does not use external LLM APIs or embedding services. The search, ranking, and confidence evaluation logic are implemented by the project team.

## 2. Selected AWS Services (Service Study)

| AWS Service | Purpose |
|---|---|
| Amazon S3 | Store the FAQ knowledge base in JSON/CSV format and host the static frontend website. |
| AWS Lambda | Process incoming questions, validate input, execute TF-IDF search, rank FAQ results, calculate confidence, and handle out-of-domain questions. |
| Amazon API Gateway | Provide HTTP API endpoints for communication between the frontend and Lambda. |
| Amazon DynamoDB | Store question logs, retrieved answers, confidence scores, and processing latency. |
| Amazon CloudWatch | Collect Lambda logs and metrics, monitor errors, and create alarms for low-confidence answers. |
| Amazon SNS | Send notifications when CloudWatch alarms are triggered. |
| AWS IAM (LabRole) | Provide the permissions required for AWS service interactions within the Academy Lab environment. |
| AWS CloudFormation / SAM | Define and deploy the infrastructure using a parameterized template. |
| AWS CodeBuild / CodePipeline | Support automated testing and CI/CD deployment. |

## 3. End-to-End Architecture Flow

### 3.1 Knowledge Base Storage

- The project stores course-related FAQ entries in JSON or CSV format.
- The knowledge base is stored in Amazon S3.
- The target dataset contains at least 500 FAQ entries.
- Each FAQ entry includes a question, answer, category, and source reference.

### 3.2 Question Processing

1. A student enters a question through the static web interface.
2. The frontend sends the request to Amazon API Gateway.
3. API Gateway invokes AWS Lambda.
4. Lambda validates the input length and request format.
5. Lambda retrieves and searches the FAQ knowledge base using TF-IDF.
6. The search engine calculates relevance scores and ranks candidate FAQ entries.

### 3.3 Confidence Evaluation and Response

- The system calculates a documented confidence score based on retrieval results.
- The system checks whether the question is outside the supported course domain.
- If the confidence score meets the configured threshold, Lambda returns the selected FAQ answer.
- Otherwise, the chatbot returns an appropriate low-confidence or out-of-domain response.

The confidence score is a retrieval-confidence indicator, not a guaranteed probability that an answer is correct. Its threshold will be evaluated using labeled test data.

### 3.4 Logging and Monitoring

- Each question and its processing result are recorded in DynamoDB.
- Lambda execution logs and custom answer-confidence metrics are sent to CloudWatch.
- CloudWatch Alarms monitor Lambda errors and low-confidence metrics.
- Amazon SNS sends notifications when configured alarms are triggered.

### 3.5 Infrastructure and CI/CD

- CloudFormation/SAM defines the AWS resources in a parameterized infrastructure template.
- CodeBuild or CodePipeline runs automated tests and supports deployment when code changes.
- Deployment must follow the permissions and resource restrictions of AWS Academy Learner Lab.

## 4. Resource Tagging Standard

All supported taggable AWS resources should use the following tags:

- `Project`: `Course-Document-QA-Chatbot`
- `Owner`: `TruongVanNgoc-24110111`
- `Environment`: `dev`
- `Week`: `1`

Tags will be applied where the AWS service supports them and the Learner Lab permissions allow the operation.

## 5. AWS Academy Lab Environment and Restrictions

- **Environment:** AWS Academy Learner Lab (VocLabs).
- **Selected Region:** `us-east-1`.
- **IAM:** Use the provided `LabRole` and permitted lab instance profile. Do not create additional IAM users or roles.
- **Service Control Policies:** Some AWS operations may be restricted by the Academy environment. AccessDenied errors and unavailable services must be documented and reported rather than bypassed.
- **Resource Management:** Resources must be tagged where permitted and stopped or deleted after each lab session according to course instructions.

## 6. Performance and Evaluation Plan

The project will be evaluated using the following targets:

| Evaluation Item | Target |
|---|---|
| FAQ knowledge base | At least 500 entries |
| Labeled test dataset | 100 sample questions |
| Retrieval algorithm | TF-IDF with scoring and ranking |
| Answer evaluation | Documented confidence score and out-of-domain handling |
| Performance | Report p50 and p95 latency |
| Accuracy | Evaluate against labeled expected answers |
| Cost | Report actual AWS usage cost |
| Lambda optimization | Evaluate memory, timeout, and concurrency constraints |

## 7. Architecture Diagram

The following diagram illustrates the system architecture, including the question-answering workflow, AWS services, monitoring components, and deployment pipeline.

```mermaid
flowchart TB
    User([Student / User])

    subgraph AWS["AWS Cloud - us-east-1"]
        subgraph App["Application Layer"]
            S3FE["Amazon S3<br/>Static Frontend"]
            API["Amazon API Gateway<br/>HTTP API"]
            Lambda["AWS Lambda<br/>Python Backend<br/>TF-IDF Search"]
            S3KB[("Amazon S3<br/>FAQ Knowledge Base<br/>JSON / CSV")]
            DDB[("Amazon DynamoDB<br/>Question Logs")]
        end

        subgraph Monitoring["Monitoring and Notification"]
            CW["Amazon CloudWatch<br/>Logs and Metrics"]
            Alarm["CloudWatch Alarms<br/>Lambda Errors / Low Confidence"]
            SNS["Amazon SNS<br/>Notifications"]
        end

        subgraph Deployment["Infrastructure and CI/CD"]
            Git["GitHub Repository"]
            Pipeline["CodeBuild / CodePipeline"]
            CFN["CloudFormation / SAM"]
        end

        IAM["AWS IAM<br/>Provided LabRole"]
    end

    User -->|Access website| S3FE
    S3FE -->|Submit question| API
    API -->|Invoke function| Lambda
    Lambda -->|Read FAQ data| S3KB
    Lambda -->|Save question and result| DDB
    Lambda -->|Return answer| API
    API -->|Display response| S3FE
    S3FE -->|Show response| User

    Lambda -->|Execution logs and metrics| CW
    CW --> Alarm
    Alarm -->|Trigger notification| SNS

    Git --> Pipeline
    Pipeline -->|Deploy infrastructure| CFN
    CFN -.->|Provision and update resources| App
    CFN -.->|Configure monitoring| Monitoring

    IAM -.->|Permissions| Lambda
```
## 8. Work Plan

- **Week 1:** Study AWS services, finalize architecture, prepare the lab environment, and define the project foundation.
- **Week 2:** Implement the TF-IDF search engine and deploy the core AWS services.
- **Week 3:** Integrate the frontend and backend, implement monitoring, alarms, SNS, and infrastructure automation.
- **Week 4:** Perform system testing, evaluate performance and cost, optimize resources, and prepare the final report and demonstration.

## 9. AI-Assisted Development Disclosure

AI tools may assist with research, code generation, debugging, and documentation. All AI-assisted work will be reviewed and understood by the team members before submission.