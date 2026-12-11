# Week 1: System Architecture & Cloud Foundation

## 1. Selected AWS Services (Service Study)
- **Amazon API Gateway**: Tiep nhan HTTP/REST requests tu client/frontend (gui cau hoi FAQ, quan ly/tai du lieu FAQ) va dinh tuyen toi AWS Lambda / backend service.
- **AWS Lambda**: Xu ly logic backend serverless — tien xu ly cau hoi, tinh toan **TF-IDF**, thuc hien **scoring/ranking** cac cau hoi/doan FAQ va tinh **confidence score** de tra ve ket qua phu hop nhat ma **khong goi bat ky external LLM API nao**.
- **Amazon S3**: Luu tru FAQ dataset goc/phien ban du lieu va du lieu chuan hoa.
- **Amazon DynamoDB**: Luu danh sach cau hoi/cau tra loi FAQ, metadata, chi muc/vector TF-IDF va log truy van/diem tin cay (confidence score).
- **AWS IAM (LabRole)**: Cap quyen thuc thi cho compute/Lambda truy cap S3, DynamoDB va CloudWatch Logs trong moi truong AWS Academy.

## 2. End-to-End Architecture Flow (FAQ + TF-IDF + Scoring/Ranking + Confidence Score)
1. **FAQ Dataset & Indexing**: FAQ dataset duoc nap va chuan hoa luu tren **Amazon S3** va **Amazon DynamoDB**; he thong tinh toan vector/trong so **TF-IDF** cho cac muc FAQ (khong dung Embedding model hay external LLM API).
2. **Query Processing & Ranking**: Nguoi dung gui cau hoi qua **Amazon API Gateway** -> **AWS Lambda** (hoac backend service) chuan hoa cau hoi, doi chieu bang **TF-IDF**, chay buoc **scoring/ranking** de xep hang cac ung vien FAQ va tinh **confidence score**.
3. **Response Delivery**: He thong tra ve cau tra loi FAQ xep hang cao nhat kem **confidence score** (hoac fallback khi diem tin cay thap hon nguong) ma khong goi bat ky external LLM API nao.

## 3. System Architecture Diagram
``mermaid
flowchart LR
    User([Student / User]) --> FE[Frontend / Client]
    FE -->|REST API| APIGW[Amazon API Gateway]
    APIGW --> Lambda[AWS Lambda / Backend<br/>TF-IDF + Scoring/Ranking + Confidence Score]

    subgraph AWS_Cloud [AWS Cloud - us-east-1]
        IAM[(IAM LabRole)] -. permissions .-> Lambda
        Lambda -->|1. Read FAQ Dataset| S3[(Amazon S3<br/>FAQ Dataset / Storage)]
        Lambda -->|2. Query FAQ & Index| DDB[(Amazon DynamoDB<br/>FAQ & Metadata)]
    end
`` 

## 4. Resource Tagging Standard
Tat ca tai nguyen AWS trong du an deu ap dung bo Tag thong nhat:
- Project: Course-Document-QA-Chatbot`n- Owner: Bao-24110078`n- Environment: dev`n- Week: 1`n
## 5. Lab Environment & SCP Notes
- Ghi nhan phien lab hien tai (oclabs, region us-east-1) co ap dung Service Control Policy (p-32kt3y81) han che mot so thao tac truc tiep qua CLI (iam:GetRole, ec2:DescribeVpcs, s3:CreateBucket, s3:ListAllMyBuckets). Se kiem tra tren moi truong **Learner Lab** de xac nhan quyen dung/gan Tag cho S3, DynamoDB, Lambda va API Gateway.