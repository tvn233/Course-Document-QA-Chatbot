
import json

from backend.lambda_function import lambda_handler


def run_test(test_name, event, expected_status, expected_result=None):
    result = lambda_handler(event, None)

    status_code = result["statusCode"]
    body = json.loads(result["body"])

    passed = status_code == expected_status

    if expected_result is not None:
        if expected_result == "success":
            passed = passed and body.get("status") == "success"

        elif expected_result == "rejected":
            passed = passed and body.get("status") == "rejected"

        elif expected_result == "error":
            passed = passed and "error" in body

    print(
        f"{test_name}: "
        f"{'PASSED' if passed else 'FAILED'}"
    )

    if not passed:
        print("Expected status:", expected_status)
        print("Actual response:", result)

    return passed


def main():
    print("=" * 60)
    print("LAMBDA FUNCTION TESTS")
    print("=" * 60)

    tests = [
        (
            "Valid question",
            {
                "body": json.dumps({
                    "question": "How can I register for a course?"
                })
            },
            200,
            "success"
        ),
        (
            "Out-of-domain question",
            {
                "body": json.dumps({
                    "question": "What is the weather today?"
                })
            },
            200,
            "rejected"
        ),
        (
            "Empty question",
            {
                "body": json.dumps({
                    "question": ""
                })
            },
            400,
            "error"
        ),
        (
            "Non-string question",
            {
                "body": json.dumps({
                    "question": 123
                })
            },
            400,
            "error"
        ),
        (
            "Question too long",
            {
                "body": json.dumps({
                    "question": "A" * 501
                })
            },
            400,
            "error"
        ),
        (
            "Invalid JSON",
            {
                "body": "{invalid json}"
            },
            400,
            "error"
        ),
        (
            "CORS preflight",
            {
                "httpMethod": "OPTIONS"
            },
            200,
            None
        )
    ]

    passed_count = 0

    for test in tests:
        if run_test(*test):
            passed_count += 1

    print("\n" + "=" * 60)
    print(f"Total tests: {len(tests)}")
    print(f"Passed: {passed_count}")
    print(f"Failed: {len(tests) - passed_count}")
    print("=" * 60)


if __name__ == "__main__":
    main()
