
import json
import os
import uuid
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path

import boto3

try:
    from .search_engine import FAQSearchEngine
except ImportError:
    from search_engine import FAQSearchEngine


DEFAULT_THRESHOLD = 0.15
MAX_QUESTION_LENGTH = 500

FAQ_BUCKET = os.environ.get("FAQ_BUCKET")
FAQ_KEY = os.environ.get("FAQ_KEY", "faq.json")
DYNAMODB_TABLE = os.environ.get("DYNAMODB_TABLE")

search_engine = None
dynamodb_table = None


def load_faq_data():
    """
    Load FAQ data from Amazon S3.
    If FAQ_BUCKET is not configured, load local faq.json.
    """

    if FAQ_BUCKET:
        s3 = boto3.client("s3")

        print(f"Loading FAQ from S3: {FAQ_BUCKET}/{FAQ_KEY}")

        response = s3.get_object(
            Bucket=FAQ_BUCKET,
            Key=FAQ_KEY
        )

        content = response["Body"].read().decode("utf-8")
        return json.loads(content)

    local_file = Path(__file__).parent / "faq.json"

    with open(local_file, "r", encoding="utf-8") as file:
        return json.load(file)


def get_search_engine():
    global search_engine

    if search_engine is None:
        faqs = load_faq_data()

        search_engine = FAQSearchEngine(
            faqs,
            threshold=DEFAULT_THRESHOLD
        )

    return search_engine


def get_dynamodb_table():
    """
    Get the DynamoDB table resource.
    """

    global dynamodb_table

    if not DYNAMODB_TABLE:
        return None

    if dynamodb_table is None:
        dynamodb = boto3.resource("dynamodb")
        dynamodb_table = dynamodb.Table(DYNAMODB_TABLE)

    return dynamodb_table


def save_question_log(question, result):
    """
    Save question and search result to DynamoDB.
    Logging errors do not interrupt chatbot responses.
    """

    try:
        table = get_dynamodb_table()

        if table is None:
            print(
                "DynamoDB logging skipped: "
                "DYNAMODB_TABLE is not configured."
            )
            return

        item = {
            "request_id": str(uuid.uuid4()),
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "question": question,
            "status": result.get("status", "unknown"),
            "confidence": Decimal(
                str(result.get("confidence", 0))
            )
        }

        table.put_item(Item=item)

        print(f"Question log saved: {item['request_id']}")

    except Exception as error:
        print(f"DynamoDB logging error: {str(error)}")


def response(status_code, body):
    """
    Format an API Gateway-compatible HTTP response.
    """

    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "Content-Type",
            "Access-Control-Allow-Methods": "OPTIONS,POST"
        },
        "body": json.dumps(body, ensure_ascii=False)
    }


def lambda_handler(event, context):
    """
    AWS Lambda entry point.
    Receives a question and returns the search result.
    """

    try:
        if event.get("httpMethod") == "OPTIONS":
            return response(200, {"message": "OK"})

        body = event.get("body", event)

        if isinstance(body, str):
            body = json.loads(body)

        if not isinstance(body, dict):
            return response(400, {
                "error": "Request body must be a JSON object."
            })

        question = body.get("question")

        if not isinstance(question, str):
            return response(400, {
                "error": "Question must be a string."
            })

        question = question.strip()

        if not question:
            return response(400, {
                "error": "Question cannot be empty."
            })

        if len(question) > MAX_QUESTION_LENGTH:
            return response(400, {
                "error": (
                    f"Question must not exceed "
                    f"{MAX_QUESTION_LENGTH} characters."
                )
            })

        engine = get_search_engine()
        result = engine.search(question)

        save_question_log(question, result)

        return response(200, result)

    except json.JSONDecodeError:
        return response(400, {
            "error": "Invalid JSON format."
        })

    except Exception as error:
        print(f"Lambda error: {str(error)}")

        return response(500, {
            "error": "Internal server error."
        })
