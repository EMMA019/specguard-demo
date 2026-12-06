# Add a retry helper to the HTTP client

## Scope
- `src/http/**`
- `tests/http_retry.rs`

## Acceptance criteria
- [ ] Retry helper in src/http/retry.rs retries on 5xx responses
- [ ] Backoff delays are capped and jittered
- [ ] tests/http_retry.rs covers the retry helper
