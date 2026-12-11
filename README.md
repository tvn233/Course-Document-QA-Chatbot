# Course-Document Q&A Chatbot

## 1. Project Overview

**Project Name:** Course-Document Q&A Chatbot Using Lambda and an S3 Knowledge Base

This project aims to develop a serverless chatbot that answers course-related questions using a TF-IDF-based information retrieval algorithm.

Users can submit questions through a web interface. The system searches a knowledge base stored in Amazon S3, ranks relevant FAQ entries, evaluates retrieval confidence, and returns an answer or an appropriate rejection message.

**Important:** This project does not use external Large Language Model (LLM) APIs, Amazon Bedrock, or external embedding services.

## 2. Main Objectives

- Build a course-related FAQ knowledge base with at least 500 entries.
- Implement TF-IDF-based search, scoring, and ranking.
- Calculate a documented retrieval-confidence score.
- Detect and reject low-confidence or out-of-domain questions.
- Build a static web interface hosted on Amazon S3.
- Deploy the backend using AWS Lambda and Amazon API Gateway.
- Store question logs in Amazon DynamoDB.
- Monitor system performance using Amazon CloudWatch.
- Send alarm notifications through Amazon SNS.
- Evaluate answer accuracy, latency, and AWS costs.

## 3. System Architecture

The planned system uses the following AWS services:

| AWS Service | Responsibility |
|---|---|
| Amazon S3 | Store FAQ data and host the static frontend. |
| AWS Lambda | Execute the TF-IDF search and answer-processing logic. |
| Amazon API Gateway | Provide HTTP endpoints for the frontend. |
| Amazon DynamoDB | Store question logs and retrieval results. |
| Amazon CloudWatch | Collect logs, metrics, and monitor errors. |
| Amazon SNS | Send notifications when alarms are triggered. |
| AWS IAM | Use the provided AWS Academy LabRole. |
| AWS CloudFormation / SAM | Define and deploy infrastructure. |
| AWS CodeBuild / CodePipeline | Support automated testing and deployment. |

### Question Processing Workflow

1. A student enters a question in the chatbot interface.
2. The frontend sends the question to API Gateway.
3. API Gateway invokes the Lambda function.
4. Lambda validates the input.
5. Lambda retrieves the FAQ knowledge base from S3.
6. TF-IDF calculates relevance scores and ranks FAQ entries.
7. Lambda evaluates confidence and checks whether the question is within the supported domain.
8. Lambda returns the selected answer or a rejection message.
9. The question and processing result are recorded in DynamoDB.

## 4. Technology Stack

- **Programming Language:** Python
- **Search Algorithm:** TF-IDF
- **Machine Learning / Text Processing Library:** scikit-learn
- **Document Processing Library:** pypdf
- **Cloud Platform:** Amazon Web Services (AWS)
- **Frontend Hosting:** Amazon S3
- **Backend:** AWS Lambda
- **API:** Amazon API Gateway
- **Database:** Amazon DynamoDB

## 5. Project Evaluation

The project targets the following evaluation criteria:

| Evaluation Item | Target |
|---|---|
| FAQ knowledge base | At least 500 entries |
| Test dataset | 100 labeled questions |
| Retrieval method | TF-IDF with scoring and ranking |
| Confidence evaluation | Documented threshold |
| Accuracy | Measured against expected answers |
| Performance | p50 and p95 latency |
| Cost | Actual AWS usage cost |

## 6. AWS Environment

- **Environment:** AWS Academy Learner Lab (VocLabs)
- **AWS Region:** `us-east-1`
- **IAM Permissions:** Use the provided `LabRole`.
- Do not create additional IAM users or roles.
- Follow AWS Academy service and resource restrictions.
- Document any `AccessDenied` errors instead of attempting to bypass restrictions.
- Stop or delete resources after each lab session according to course instructions.

## 7. Repository Structure

```text
Course-Document-QA-Chatbot/
├── backend/
│   ├── document_processor.py
│   ├── lambda_function.py
│   ├── search_engine.py
│   ├── requirements.txt
│   └── test_document_processor.py
├── docs/
│   └── week1-architecture.md
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
├── tests/
│   └── test_questions.csv
├── documents/
├── architecture/
├── infrastructure/
├── knowledge_base/
├── .gitignore
└── README.md
```

## 8. Development Roadmap

| Week | Tasks |
|---|---|
| Week 1 | Study AWS services, finalize architecture, prepare the lab environment, and establish the project foundation. |
| Week 2 | Implement TF-IDF search and deploy core AWS services. |
| Week 3 | Integrate frontend and backend, configure monitoring, alarms, SNS, and infrastructure automation. |
| Week 4 | Test the complete system, evaluate performance and cost, optimize resources, and prepare the final demonstration. |

## 9. Team and Ownership

**System Owner:** Truong Van Ngoc
**Student ID:** 24110111

**Project Owner Tag:**
`TruongVanNgoc-24110111`

## 10. AI-Assisted Development

AI tools may be used for research, code generation, debugging, and documentation. All generated or assisted work must be reviewed, tested, and understood by the project team before submission.