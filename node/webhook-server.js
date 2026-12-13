"use strict";

const crypto = require("node:crypto");
const http = require("node:http");

const PORT = Number(process.env.PORT || 3000);
const WEBHOOK_SECRET = process.env.PSM_WEBHOOK_SECRET;
const MAX_CLOCK_SKEW_SECONDS = 5 * 60;

if (!WEBHOOK_SECRET) {
  throw new Error("Set PSM_WEBHOOK_SECRET to the secret_key returned at webhook registration.");
}

function verifySignature(rawBody, timestamp, signatureHeader) {
  if (!timestamp || !signatureHeader) return false;

  const timestampSeconds = Number(timestamp);
  if (!Number.isInteger(timestampSeconds)) return false;
  if (Math.abs(Math.floor(Date.now() / 1000) - timestampSeconds) > MAX_CLOCK_SKEW_SECONDS) {
    return false;
  }

  const expectedHex = crypto
    .createHmac("sha256", WEBHOOK_SECRET)
    .update(Buffer.concat([Buffer.from(timestamp + ".", "utf8"), rawBody]))
    .digest("hex");
  const expected = Buffer.from("sha256=" + expectedHex, "utf8");
  const received = Buffer.from(signatureHeader, "utf8");

  return expected.length === received.length && crypto.timingSafeEqual(expected, received);
}

const server = http.createServer((req, res) => {
  if (req.method !== "POST" || req.url !== "/webhooks/postscanmail") {
    res.writeHead(404).end("Not found");
    return;
  }

  const chunks = [];
  req.on("data", (chunk) => chunks.push(chunk));
  req.on("end", () => {
    const rawBody = Buffer.concat(chunks);
    const timestamp = req.headers["x-postscanmail-timestamp"];
    const signature = req.headers["x-postscanmail-signature"];

    if (!verifySignature(rawBody, timestamp, signature)) {
      res.writeHead(401).end("Invalid webhook signature");
      return;
    }

    let event;
    try {
      event = JSON.parse(rawBody.toString("utf8"));
    } catch {
      res.writeHead(400).end("Invalid JSON");
      return;
    }

    const eventId = event.event_id || req.headers["x-postscanmail-event-id"];
    const eventName = event.event_name || req.headers["x-postscanmail-event"];

    // Persist eventId with your application before doing work. Ignore duplicates.
    console.log("Verified PostScan Mail webhook:", { eventId, eventName });

    // Acknowledge quickly. Process long-running work asynchronously after persisting.
    res.writeHead(204).end();
  });
});

server.listen(PORT, () => {
  console.log(`Webhook receiver listening on port ${PORT}`);
});
