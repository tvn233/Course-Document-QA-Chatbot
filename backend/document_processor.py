
from pathlib import Path
from pypdf import PdfReader


# Cấu hình chia đoạn
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50


def split_text(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    """
    Chia văn bản thành các đoạn nhỏ (chunks).
    Mỗi chunk có tối đa chunk_size từ.
    Các chunk liên tiếp giữ lại overlap từ để không mất ngữ cảnh.
    """

    words = text.split()

    if not words:
        return []

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be >= 0 and smaller than chunk_size")

    chunks = []
    start = 0

    while start < len(words):
        end = start + chunk_size
        chunk_words = words[start:end]

        chunks.append(" ".join(chunk_words))

        if end >= len(words):
            break

        start = end - overlap

    return chunks


def extract_pdf(file_path):
    """
    Đọc nội dung PDF.
    Trả về danh sách các trang có văn bản.
    """

    reader = PdfReader(str(file_path))
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            pages.append({
                "page": page_number,
                "text": text
            })

    return pages


def extract_txt(file_path):
    """
    Đọc nội dung file TXT.
    """

    text = Path(file_path).read_text(encoding="utf-8")

    if not text.strip():
        return []

    return [{
        "page": None,
        "text": text
    }]


def process_document(file_path):
    """
    Đọc một tài liệu PDF hoặc TXT,
    sau đó chia nội dung thành các chunks.
    """

    file_path = Path(file_path)
    extension = file_path.suffix.lower()

    if extension == ".pdf":
        pages = extract_pdf(file_path)
    elif extension == ".txt":
        pages = extract_txt(file_path)
    else:
        raise ValueError(f"Unsupported file type: {extension}")

    all_chunks = []

    for page_data in pages:
        chunks = split_text(page_data["text"])

        for chunk in chunks:
            all_chunks.append({
                "source": file_path.name,
                "page": page_data["page"],
                "text": chunk
            })

    # Gán ID cho từng chunk trong tài liệu
    for index, chunk in enumerate(all_chunks, start=1):
        chunk["chunk_id"] = index

    return all_chunks
