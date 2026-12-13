# PostScan Mail Virtual Mailbox API – Code Examples

Minimal examples demonstrating how to use the PostScan Mail Virtual Mailbox API and Mail Scanning API using:

- Node.js (JavaScript)
- Python
- cURL

These examples show how to retrieve, manage, automate, and process physical mail digitally using the PostScan Mail Developer API.

These examples are for developer enablement only and are not production code. Use environment variables and placeholder values only. Never commit real API keys, webhook secrets, or customer data.

## 🚀 What You Can Do with the API

- Retrieve mail items and scanned documents
- Read AI-generated mail summaries when available
- View and manage account automation settings
- Enable or disable Auto Scan, Auto Shred, Auto Discard, and Auto AI Summary
- Perform mail item actions such as Open, Cancel Open, Discard, Cancel Discard, Rescan, Cancel Rescan, Shred, and Cancel Shred
- Receive webhook notifications when mail is assigned or an operation completes
- Integrate PostScan Mail data and workflows into applications, CRMs, or internal systems

## 🔐 Access Requirement

To use these APIs, you must have:

- An active PostScan Mail account
- Access to the Developer API

If you do not yet have access, requests will fail even if the endpoints are reachable.

📧 Contact [api@postscanmail.com](mailto:api@postscanmail.com) for onboarding and API support.

## 🌐 Base URL

```text
https://api.postscanmail.com/api/account-docs/v2
```

## 🔑 Authentication

All API requests require an API key using this header:

```text
x-api-key: YOUR_API_KEY
```

## ⚙️ Setup

Set the common environment variables:

```bash
export PSM_BASE_URL="https://api.postscanmail.com/api/account-docs/v2"
export PSM_API_KEY="YOUR_API_KEY"
```

Mail Item Action examples also require:

```bash
export ADDRESS_ID="YOUR_ADDRESS_ID"
export MAIL_IDS="MAIL_ID_1,MAIL_ID_2"
```

Replace placeholders with IDs from your own authorized PostScan Mail account.

## 📁 Repository Structure

```text
api-examples/
├── node/
│   ├── mail-items-list.js
│   ├── automation-status.js
│   ├── automation-toggle.js
│   ├── open-items.js
│   ├── cancel-open-items.js
│   ├── discard-items.js
│   ├── cancel-discard-items.js
│   ├── rescan-items.js
│   ├── cancel-rescan-items.js
│   ├── shred-items.js
│   ├── cancel-shred-items.js
│   └── webhook-server.js
│
├── python/
│   ├── mail_items_list.py
│   ├── automation_status.py
│   ├── automation_toggle.py
│   ├── open_items.py
│   ├── cancel_open_items.py
│   ├── discard_items.py
│   ├── cancel_discard_items.py
│   ├── rescan_items.py
│   ├── cancel_rescan_items.py
│   ├── shred_items.py
│   ├── cancel_shred_items.py
│   ├── webhook_server.py
│   └── requirements.txt
│
└── curl/
    ├── mail-items-list.sh
    ├── automation-status.sh
    ├── automation-toggle.sh
    ├── open-items.sh
    ├── cancel-open-items.sh
    ├── discard-items.sh
    ├── cancel-discard-items.sh
    ├── rescan-items.sh
    ├── cancel-rescan-items.sh
    ├── shred-items.sh
    ├── cancel-shred-items.sh
    └── manage_webhook.sh
```

## 📬 Core Examples

### Mail Items

Retrieve mail items received in the account:

```http
GET /items
```

The response may include `mail_id`, `sender_name`, `address_id`, `cover_image`, `pdf_content`, mail item metadata, `ai_summary`, and `ai_summary_version`.

When an AI summary is not available:

```json
{
  "ai_summary": [],
  "ai_summary_version": null
}
```

Example files:

- Node.js: `node/mail-items-list.js`
- Python: `python/mail_items_list.py`
- cURL: `curl/mail-items-list.sh`

## 🤖 AI Summary Support

AI-generated mail summaries are returned through the existing `GET /items` endpoint. No separate AI Summary endpoint is required.

When available, the response can include:

```json
{
  "ai_summary": [
    "Sender: ...",
    "Subject: ...",
    "Text Summary:",
    "...",
    "Key Insights:",
    "...",
    "Required Customer Actions:",
    "..."
  ],
  "ai_summary_version": "Version 2"
}
```

## ⚡ Automation Examples

### Automation Status

Retrieve current system user-defined automation settings:

```http
GET /user-defined-rules/system-user-defined-rules
```

Supported automation fields include `auto_scan`, `auto_shred`, `auto_discard`, and `auto_ai_summary`.

Example files:

- Node.js: `node/automation-status.js`
- Python: `python/automation_status.py`
- cURL: `curl/automation-status.sh`

### Automation Toggle

Enable or disable a supported automation rule:

```http
PUT /user-defined-rules/update-system-user-defined-rule
```

Supported `automation_name` values include `auto_scan`, `auto_shred`, `auto_discard`, and `auto_ai_summary`.

Example request body:

```json
{
  "automation_name": "auto_ai_summary",
  "is_active": 1,
  "sort_order": "desc"
}
```

Use `is_active: 1` to enable a rule and `is_active: 0` to disable it.

Example files:

- Node.js: `node/automation-toggle.js`
- Python: `python/automation_toggle.py`
- cURL: `curl/automation-toggle.sh`

## 📮 Mail Item Action Examples

Mail Item Actions are scoped to a mailing address:

```text
/addresses/{address_id}/items/actions/...
```

| Action | Request | Cancel |
| --- | --- | --- |
| Open | `POST /addresses/{address_id}/items/actions/open` | `POST /addresses/{address_id}/items/actions/open/cancel` |
| Discard | `POST /addresses/{address_id}/items/actions/discard` | `POST /addresses/{address_id}/items/actions/discard/cancel` |
| Rescan | `POST /addresses/{address_id}/items/actions/rescan` | `POST /addresses/{address_id}/items/actions/rescan/cancel` |
| Shred | `POST /addresses/{address_id}/items/actions/shred` | `POST /addresses/{address_id}/items/actions/shred/cancel` |

Example files use the matching action name in each language folder, such as `open-items.js`, `open_items.py`, or `open-items.sh`, with corresponding cancel, discard, rescan, and shred examples.

Use the request body documented for each specific action. The required fields can vary by action.

## 🔔 Webhook Examples

Webhooks notify your HTTPS endpoint when a mail item is assigned or a supported operation completes. The examples include a cURL script to manage the webhook and small Node.js and Python receivers that verify incoming signatures.

### Register and manage a webhook

Register one HTTPS target URL for an API key:

```http
POST /webhooks
```

Example request:

```json
{
  "target_url": "https://your-domain.example/webhooks/postscanmail"
}
```

The response includes `data.client_id` and `data.secret_key`. Save the secret securely; it is returned only when the webhook is registered. Only one webhook is allowed per API key. Revoking the API key also removes its webhook.

Configure individual events:

```http
PUT /webhooks/{client_id}/events
```

Update the target URL with `PUT /webhooks/{client_id}`. Delete a webhook with `DELETE /webhooks/{client_id}`. All events are enabled at registration and are enabled again when the target URL changes. Only events included in an event configuration request change; omitted event settings remain unchanged.

The cURL script supports these actions:

```bash
bash curl/manage_webhook.sh register
bash curl/manage_webhook.sh configure-events
bash curl/manage_webhook.sh update-url
bash curl/manage_webhook.sh delete
```

Set `PSM_WEBHOOK_URL` before registration or URL updates. Set `PSM_WEBHOOK_CLIENT_ID` before event configuration, URL updates, or deletion.

### Supported notifications

| Event | When it is sent |
| --- | --- |
| `mail_item.received` | A mail item is assigned to an account address |
| `mail_item.scan_completed` | Open & Scan completes successfully |
| `mail_item.rescan_completed` | Rescan completes successfully |
| `mail_item.discard_completed` | Discard completes successfully |
| `mail_item.shred_completed` | Shred completes successfully |
| `mail_item.consolidation_completed` | Consolidation completes successfully |
| `mail_item.forward_completed` | Forward completes successfully |
| `mail_item.pickup_completed` | Pickup completes successfully |

Notifications are sent only for enabled events and only after successful completion. They are not progress notifications.

### Verify webhook signatures

Webhook requests include these headers:

- `X-PostScanMail-Event`: event name
- `X-PostScanMail-Event-Id`: unique event ID, also included in the payload as `event_id`
- `X-PostScanMail-Timestamp`: Unix timestamp in seconds
- `X-PostScanMail-Signature`: HMAC-SHA256 signature formatted as `sha256=<hex digest>`

The Node.js and Python receivers verify the signature using the raw request body:

1. Build the signed message from the timestamp header value, a dot (`.`), and the raw request body.
2. Compute HMAC-SHA256 with the webhook `secret_key`.
3. Constant-time compare the computed `sha256=<hex digest>` value with `X-PostScanMail-Signature`.
4. Reject timestamps more than five minutes from the server clock.
5. Use the event ID to detect and ignore duplicate deliveries.

Return a 2xx response within 10 seconds. Redirects are not followed. Failed deliveries (non-2xx response, timeout, or connection error) are retried up to three attempts total, after about one minute and then five minutes. A delivery failure does not undo the completed assignment or operation.

### Run the webhook receivers

Node.js (Node.js 18+):

```bash
cd node
export PSM_WEBHOOK_SECRET="YOUR_WEBHOOK_SECRET"
node webhook-server.js
```

Python:

```bash
cd python
pip install -r requirements.txt
export PSM_WEBHOOK_SECRET="YOUR_WEBHOOK_SECRET"
python webhook_server.py
```

The Node.js receiver listens on port 3000 by default; the Python receiver listens on port 8000. Both accept `POST /webhooks/postscanmail`. The sample servers use plain HTTP locally; expose them through an HTTPS tunnel or terminate TLS at a reverse proxy before registering the HTTPS URL.

## ▶️ Running the Examples

### Node.js

Requires Node.js 18+.

```bash
cd node
node mail-items-list.js
```

Example Mail Item Action:

```bash
export ADDRESS_ID="YOUR_ADDRESS_ID"
export MAIL_IDS="MAIL_ID_1,MAIL_ID_2"
node open-items.js
```

### Python

```bash
cd python
pip install -r requirements.txt
python mail_items_list.py
```

Example Mail Item Action:

```bash
export ADDRESS_ID="YOUR_ADDRESS_ID"
export MAIL_IDS="MAIL_ID_1,MAIL_ID_2"
python open_items.py
```

### cURL

```bash
cd curl
bash mail-items-list.sh
```

Example Mail Item Action:

```bash
export ADDRESS_ID="YOUR_ADDRESS_ID"
export MAIL_IDS="MAIL_ID_1,MAIL_ID_2"
bash open-items.sh
```

## ⚠️ Error Handling

The API may return structured errors such as:

```json
{
  "code": 433,
  "message": "You don't have access to the API specified."
}
```

Your integration should check both the HTTP status and the API response code and message.

Mail Item Actions can also fail because of invalid or unauthorized address IDs, mail items that do not belong to the specified address, unsupported item types or statuses, verification requirements, account or subscription restrictions, or invalid action-specific parameters.

Refer to the API documentation repository for the full error reference.

## 🔄 Versioning

GitHub Releases are used to track updates to these examples.

- `v1.0.0` — Initial examples for Mail Items and Automation
- `v1.1.0` — Added Mail Item Action examples
- `v1.2.0` — Updated examples and documentation for AI Summary and Auto AI Summary support
- `v1.3.0` — Added webhook management and signed notification receiver examples

Use the latest release for the most current examples.

## ⚠️ Security Notes

- Never commit a real API key or webhook secret.
- Never commit real customer data.
- Do not publish real mail IDs or address IDs.
- Use environment variables for credentials and account-specific values.
- Do not expose API keys or webhook secrets in logs or public error reports.
- API access is restricted to registered and authorized PostScan Mail accounts.

## 💬 Support

For Developer API onboarding, access questions, or integration support:

📧 [api@postscanmail.com](mailto:api@postscanmail.com)
