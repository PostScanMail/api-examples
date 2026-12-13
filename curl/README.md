# cURL Examples

## Setup

Set the API base URL and your Developer API key:

```bash
export PSM_BASE_URL="https://api.postscanmail.com/api/account-docs/v2"
export PSM_API_KEY="YOUR_API_KEY"
```

For item actions:

```bash
export ADDRESS_ID="ADDRESS_ID"
export MAIL_IDS="MAIL_ID_1,MAIL_ID_2"
```

For webhooks, set the HTTPS URL of your webhook receiver:

```bash
export PSM_WEBHOOK_URL="https://your-domain.example/webhooks/postscanmail"
```

## Run

Run the existing API examples:

```bash
bash mail-items-list.sh
bash automation-status.sh
bash automation-toggle.sh auto_scan 1
bash open-items.sh
bash cancel-open-items.sh
```

## Webhooks

The webhook script supports registration, event configuration, changing the target URL, and deletion.

### Register

```bash
bash manage_webhook.sh register
```

The response returns `data.client_id` and `data.secret_key`. Save both securely. The secret is returned only when the webhook is registered. Only one webhook is allowed per API key.

### Configure events

Set the webhook client ID returned during registration:

```bash
export PSM_WEBHOOK_CLIENT_ID="YOUR_WEBHOOK_CLIENT_ID"
bash manage_webhook.sh configure-events
```

The example enables `mail_item.received` and disables `mail_item.scan_completed`. Only events included in an event configuration request change; omitted events keep their current settings.

Supported events:

- `mail_item.received`
- `mail_item.scan_completed`
- `mail_item.rescan_completed`
- `mail_item.discard_completed`
- `mail_item.shred_completed`
- `mail_item.consolidation_completed`
- `mail_item.forward_completed`
- `mail_item.pickup_completed`

All events are enabled when the webhook is registered. Changing the target URL enables all events again.

### Change the target URL

```bash
export PSM_WEBHOOK_URL="https://new-domain.example/webhooks/postscanmail"
bash manage_webhook.sh update-url
```

Changing the target URL enables all events again.

### Delete the webhook

```bash
bash manage_webhook.sh delete
```

PostScan Mail sends notifications to the registered HTTPS URL after the relevant mail assignment or operation completes successfully. The cURL examples manage the webhook; they do not receive notification requests. See the Node.js and Python examples for webhook receivers and signature verification.

## Support

Email: [**api@postscanmail.com**](mailto:api@postscanmail.com)
