# Live API verification checklist

This release has been tested with synthetic data and mocked HTTP responses only. Live API behavior has not been verified. The tool does not call a CAPTCHA service.

- Verify permissions and data retention with the owner before any live request. Record reviewer, revision, date, environment and approval reference. Keep credentials private.
- Confirm MLM ownership, pack sizes, titles and currency, and compare amount and regular_amount for the same marketplace channel. Check both runs use identical item IDs and pack definitions.
- Check one authorized example and compare against an approved reference. Report sanitized differences only. Test redirects, denial, throttling and verification with mocks. Stop on unexpected pages. Never trigger real challenges for testing.
- Review restrictions on redistribution and public claims. Do not imply provider endorsement or CAPTCHA compatibility.

Decision: pending.
