#!/usr/bin/env bash
set -euo pipefail

COMPOSE="docker compose -f dev/localstack/docker-compose.yml"
AWS="$COMPOSE exec -T localstack awslocal"

DLQ_URL=$($AWS sqs create-queue --queue-name better-farm-events-dlq \
  --query 'QueueUrl' --output text)
DLQ_ARN=$($AWS sqs get-queue-attributes --queue-url "$DLQ_URL" \
  --attribute-names QueueArn --query 'Attributes.QueueArn' --output text)

QUEUE_URL=$($AWS sqs create-queue --queue-name better-farm-events \
  --attributes "{\"RedrivePolicy\":\"{\\\"deadLetterTargetArn\\\":\\\"$DLQ_ARN\\\",\\\"maxReceiveCount\\\":\\\"3\\\"}\"}" \
  --query 'QueueUrl' --output text)
QUEUE_ARN=$($AWS sqs get-queue-attributes --queue-url "$QUEUE_URL" \
  --attribute-names QueueArn --query 'Attributes.QueueArn' --output text)

TOPIC_ARN=$($AWS sns create-topic --name better-farm-events \
  --query 'TopicArn' --output text)

$AWS sns subscribe --topic-arn "$TOPIC_ARN" --protocol sqs \
  --notification-endpoint "$QUEUE_ARN" --attributes RawMessageDelivery=true \
  --output text > /dev/null

echo "SNS_EVENTS_TOPIC_ARN=$TOPIC_ARN"
echo "SQS_EVENTS_QUEUE_URL=$QUEUE_URL"
echo "SQS_EVENTS_DLQ_URL=$DLQ_URL"
