# Public catalogue fields

Extend the `ideas` array, one record per unique project. Keep this JSON as the source of truth for the public showcase.

Required fields: `id` (B001 etc.), `title`, `customer`, `problem`, `description`, `date`, `status` (research, prototype, testing, interest, validated, paused), `url` (relative browser-only demo), `reel` (relative bilingual player), `instagram` (confirmed permalink, or null until posted), `resource_keyword`, `waitlist_keyword`. Never call a concept validated until genuine recurring payment is confirmed.

Optional public aggregate signals: `waitlist_count`, `willing_to_pay_count` (explicit unique waitlist prospects), `updated_at`. Null or absent = unknown, no data available. Zero only after a verified check. No individual handles, comments, PII, prices or private payment details in the public repo. Actual lead, revenue, cost and support evidence is maintained privately. The archive is excluded from targets.
