# Python SDK

The SDK is the explicit integration surface for authorised customer applications. It sends only caller-selected trace fields to the configured VERITYOPS API. It must not monkey-patch frameworks, intercept traffic, or capture data implicitly.

Implementation is tracked separately. The SDK will use bounded payloads, request timeouts, optional redaction, explicit configuration, and documented behaviour when the VERITYOPS API is unavailable.
