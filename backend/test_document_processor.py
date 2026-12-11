
from pathlib import Path
from document_processor import process_document


# Lấy đường dẫn thư mục documents ở project root
PROJECT_DIR = Path(__file__).resolve().parent.parent
DOCUMENTS_DIR = PROJECT_DIR / "documents"


def main():
    files = [
        path
        for path in DOCUMENTS_DIR.iterdir()
        if path.is_file() and path.suffix.lower() in [".pdf", ".txt"]
    ]

    if not files:
        print("No PDF or TXT documents found!")
        print(f"Please add a document to: {DOCUMENTS_DIR}")
        return

    for file_path in files:
        print("\n" + "=" * 60)
        print(f"Document: {file_path.name}")

        try:
            chunks = process_document(file_path)

            print(f"Total chunks: {len(chunks)}")

            if not chunks:
                print("WARNING: No text extracted from this document.")
                print("The PDF may be scanned or contain no selectable text.")
                continue

            for chunk in chunks[:3]:
                print("\n" + "-" * 40)
                print(f"Chunk ID: {chunk['chunk_id']}")
                print(f"Page: {chunk['page']}")
                print(f"Source: {chunk['source']}")
                print(f"Content: {chunk['text'][:300]}")

        except Exception as error:
            print(f"ERROR processing {file_path.name}: {error}")


if __name__ == "__main__":
    main()
