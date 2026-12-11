# Week 1: System Architecture & Cloud Foundation

## 1. Selected AWS Services (Service Study)
- **Amazon S3**: Lưu trữ tài liệu môn học gốc (`raw-documents/`) và dữ liệu đã tách đoạn/chunk (`processed-chunks/`).
- **AWS Lambda / Amazon EC2**: Xử lý backend API (nhận câu hỏi, trích xuất văn bản tài liệu, điều phối luồng RAG).
- **Amazon Bedrock / Embedding & LLM Service**: Tạo vector embedding cho tài liệu và sinh câu trả lời dựa trên ngữ cảnh truy xuất.
- **Amazon DynamoDB**: Lưu metadata tài liệu, lịch sử phiên chat và trạng thái xử lý file.
- **Amazon VPC**: Cô lập mạng cho tầng compute và kiểm soát truy cập qua Security Groups.
- **AWS IAM (`LabRole`)**: Cấp quyền truy cập giữa compute service tới S3, DynamoDB và các dịch vụ AI trong môi trường AWS Academy.

## 2. End-to-End Architecture Flow
1. **Document Ingestion**: Người dùng tải tài liệu học tập (PDF/TXT/DOCX) từ `frontend` qua `backend` API lên S3 (`raw-documents/`).
2. **Indexing & Storage**: Service xử lý đọc tài liệu, chia nhỏ (chunking), tạo embedding và lưu metadata vào DynamoDB / vector store (`processed-chunks/`).
3. **Question Answering (RAG)**: Người dùng gửi câu hỏi -> hệ thống tìm các đoạn văn bản liên quan nhất -> gửi prompt kèm ngữ cảnh tới LLM để trả về câu trả lời có trích dẫn nguồn.

## 3. Resource Tagging Standard
Tất cả tài nguyên AWS trong dự án đều áp dụng bộ Tag thống nhất:
- `Project`: `Course-Document-QA-Chatbot`
- `Owner`: `Bao-24110078`
- `Environment`: `dev`
- `Week`: `1`

## 4. Lab Environment & SCP Notes
- Ghi nhận môi trường AWS Academy (`voclabs`, region `us-east-1`) có áp dụng Service Control Policy (`p-32kt3y81`) hạn chế một số thao tác trực tiếp qua CLI; cần phối hợp tài nguyên/bucket có sẵn của lab hoặc thao tác theo hướng dẫn cụ thể của bài lab.
```mermaid
flowchart LR
    User([Student / User]) --> FE[Frontend UI]
    FE --> BE[Backend API\nLambda / EC2 in VPC]

    subgraph AWS_Cloud [AWS Cloud - us-east-1]
        IAM[(IAM LabRole)] -. permissions .-> BE
        BE -->|1. Upload / Read| S3[(Amazon S3\nraw-documents/\nprocessed-chunks/)]
        BE -->|2. Metadata & History| DDB[(Amazon DynamoDB)]
        BE -->|3. Embed & Generate QA| Bedrock[Amazon Bedrock / LLM]
    end
