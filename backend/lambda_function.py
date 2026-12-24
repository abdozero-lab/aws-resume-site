import json
import os

import boto3

table = boto3.resource("dynamodb").Table(os.environ["TABLE_NAME"])


def lambda_handler(event, context):
    # Add 1 to the stored number and get the new value back.
    result = table.update_item(
        Key={"id": "website"},
        UpdateExpression="ADD visits :one",
        ExpressionAttributeValues={":one": 1},
        ReturnValues="UPDATED_NEW",
    )
    count = int(result["Attributes"]["visits"])

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json",
            # Only this website may read the answer from a browser.
            "Access-Control-Allow-Origin": os.environ["ALLOWED_ORIGIN"],
        },
        "body": json.dumps({"count": count}),
    }
