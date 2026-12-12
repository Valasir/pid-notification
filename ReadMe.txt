# 🚆 PID Train Departure & Delay Notifier

Real-time train departure and delay notifications for **PID (Prague Integrated Transport)** using the **Golemio API** and **ntfy.sh**. Designed to be triggered on demand via **NFC tags** (using MacroDroid) or scheduled automatically via `cron`, with built-in multi-user support.

---

## ⚙️ How It Works

1. **Trigger:** A user taps their phone on an NFC tag (e.g., by the front door).
2. **Webhook Request:** **MacroDroid** on Android sends an HTTP request to a self-hosted **Flask** webhook server, passing the user's unique `ntfy.sh` topic as a parameter.
3. **Data Fetch:** The Flask server executes `Api_Import.py` with the target topic. The script queries the **Golemio PID Departure Boards API** for upcoming trains from the configured station, filtering by destination.
4. **Notification:** The script formats the next 5 departures (line, destination, scheduled time, and current delay in minutes) and pushes them to `https://ntfy.sh/<TOPIC>`.
5. **Delivery:** The **ntfy** app on the user's phone immediately displays the notification—only to the person who tapped the tag.

```text
[NFC Tag] ──▶ [MacroDroid (Android)] ──▶ [Flask Webhook (Ubuntu)]
                                                   │
                                                   ▼
[Phone Notification] ◀── [ntfy.sh] ◀── [Api_Import.py] ◀── [Golemio PID API