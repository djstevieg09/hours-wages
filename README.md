# Hours & Wages

A phone app for logging shifts and working out pay (UK, GBP). Open it in Safari on an iPhone and choose **Share → Add to Home Screen**.

- Each worker has a profile with a 4-digit PIN, an hourly rate, a WhatsApp number and an email address.
- Tap a day, enter start and finish times. Paid for the full time at work; overnight shifts count into the next day.
- Daily pay, Monday–Sunday weekly totals and the month total.
- Month-end PDF, sent via the phone's share menu (WhatsApp, Mail).
- All data stays on the phone (browser storage). Use **My details → Save a backup file** now and then.

Edit `src/app.html`, then run `python3 src/build.py` to regenerate `index.html`, `manifest.json`, `sw.js` and the icons.
