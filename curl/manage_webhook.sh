#!/usr/bin/env bash
set -euo pipefail

: "${PSM_API_KEY:?Set PSM_API_KEY}"
PSM_API_BASE="${PSM_API_BASE:-https://api.postscanmail.com/api/account-docs/v2}"
ACTION="${1:-register}"
COMMON_ARGS=(--silent --show-error --include --header "x-api-key: ${PSM_API_KEY}")

case "${ACTION}" in
  register)
    : "${PSM_WEBHOOK_URL:?Set PSM_WEBHOOK_URL to your public HTTPS receiver URL}"
    # Save data.client_id and data.secret_key from the response.
    # The secret is returned only at registration.
    curl "${COMMON_ARGS[@]}" \
      --request POST "${PSM_API_BASE}/webhooks" \
      --header "Content-Type: application/json" \
      --data "{\"target_url\":\"${PSM_WEBHOOK_URL}\"}"
    ;;
  configure-events)
    : "${PSM_WEBHOOK_CLIENT_ID:?Set PSM_WEBHOOK_CLIENT_ID}"
    # Only listed events change; omitted events keep their current setting.
    curl "${COMMON_ARGS[@]}" \
      --request PUT "${PSM_API_BASE}/webhooks/${PSM_WEBHOOK_CLIENT_ID}/events" \
      --header "Content-Type: application/json" \
      --data '{
        "events": [
          {"event": "mail_item.received", "is_active": true},
          {"event": "mail_item.scan_completed", "is_active": false}
        ]
      }'
    ;;
  update-url)
    : "${PSM_WEBHOOK_CLIENT_ID:?Set PSM_WEBHOOK_CLIENT_ID}"
    : "${PSM_WEBHOOK_URL:?Set PSM_WEBHOOK_URL to your new public HTTPS receiver URL}"
    curl "${COMMON_ARGS[@]}" \
      --request PUT "${PSM_API_BASE}/webhooks/${PSM_WEBHOOK_CLIENT_ID}" \
      --header "Content-Type: application/json" \
      --data "{\"target_url\":\"${PSM_WEBHOOK_URL}\"}"
    ;;
  delete)
    : "${PSM_WEBHOOK_CLIENT_ID:?Set PSM_WEBHOOK_CLIENT_ID}"
    curl "${COMMON_ARGS[@]}" \
      --request DELETE "${PSM_API_BASE}/webhooks/${PSM_WEBHOOK_CLIENT_ID}"
    ;;
  *)
    echo "Usage: $0 [register|configure-events|update-url|delete]" >&2
    exit 2
    ;;
esac
