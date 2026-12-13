# Python Examples

This folder contains examples for retrieving mail, managing automation rules, requesting mail item actions, and receiving webhook notifications.

## Requirements

- Python 3.9+
- `requests`

Install dependencies:

```bash
pip install -r requirements.txt
```

The webhook receiver example uses only the Python standard library.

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

## Existing API Request Examples

Use the existing Python request examples in this folder for the current API requests. They use `PSM_BASE_URL` and `PSM_API_KEY` from the setup above.

### Mail items

```http
GET /items?sort_order=desc&page=1
```

Retrieves the account's mail items, including available address information, image or PDF links, metadata, and AI summary fields.

### Automation status and settings

```http
GET /user-defined-rules/system-user-defined-rules
PUT /user-defined-rules/update-system-user-defined-rule
```

The update request uses `automation_name` (for example, `auto_scan`, `auto_shred`, `auto_discard`, or `auto_ai_summary`) and `is_active` (`1` to enable or `0` to disable).

### Mail item actions

Mail item actions are scoped to an address:

```text
/addresses/{address_id}/items/actions/...
```

The existing examples cover requesting and cancelling Open & Scan:

```http
POST /addresses/{address_id}/items/actions/open
POST /addresses/{address_id}/items/actions/open/cancel
```

The same API area also supports Discard, Rescan, and Shred actions and their cancellation requests. Refer to the corresponding example and endpoint documentation for each action's required request body.

## Webhooks

The webhook receiver example verifies signed notifications from PostScan Mail. Register the receiver at a publicly reachable HTTPS URL. During local development, use an HTTPS tunnel that forwards to the local server.

From the `python/` directory, register the HTTPS URL:

```bash
export PSM_WEBHOOK_URL="https://your-domain.example/webhooks/postscanmail"
bash ../curl/manage_webhook.sh register
```

The response returns `data.client_id` and `data.secret_key`. Save both securely. The secret is returned only during registration; set it as `PSM_WEBHOOK_SECRET`. Only one webhook is allowed per API key.

Run the receiver:

```bash
export PSM_WEBHOOK_SECRET="YOUR_WEBHOOK_SECRET"
python webhook_server.py
```

By default, it listens on port 8000 and accepts `POST /webhooks/postscanmail`. Set `PORT` to use a different port. The example uses HTTP locally; terminate TLS at your HTTPS tunnel, load balancer, or reverse proxy.

### Signature verification

The receiver verifies the request before parsing its JSON:

1. Reads the raw request body bytes.
2. Builds the signed message from the `X-PostScanMail-Timestamp` value, a dot (`.`), and the raw request body.
3. Computes HMAC-SHA256 using `PSM_WEBHOOK_SECRET`.
4. Constant-time compares `sha256=<hex digest>` with `X-PostScanMail-Signature`.
5. Rejects timestamps more than five minutes from the server clock.

It returns HTTP 401 for an invalid signature and HTTP 400 for invalid JSON. A valid notification is logged by event ID and name, then acknowledged with HTTP 204.

### Process notifications safely

- Persist the event ID before returning 2xx and use it to ignore duplicate deliveries.
- Queue slow work and acknowledge quickly. PostScan Mail expects a 2xx response within 10 seconds.
- Keep the webhook secret out of source control and logs.
- Do not assume delivery order.

Failed deliveries (non-2xx response, timeout, or connection error) are retried up to three attempts total, after about one minute and then five minutes. A failed notification does not reverse the completed mail operation.

### Supported events

- `mail_item.received`
- `mail_item.scan_completed`
- `mail_item.rescan_completed`
- `mail_item.discard_completed`
- `mail_item.shred_completed`
- `mail_item.consolidation_completed`
- `mail_item.forward_completed`
- `mail_item.pickup_completed`

Each payload includes `event_name`, `event_id`, `created_at`, and event-specific `data`. A forward-completed notification may include multiple mail items in its `data` array.

See the [cURL README](../curl/README.md) for webhook registration and event configuration, and the [repository README](../README.md) for the full webhook overview.

## Support

Email: [**api@postscanmail.com**](mailto:api@postscanmail.com)
