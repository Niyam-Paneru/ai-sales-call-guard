# AI Sales Call Guard

This is a sales-call project whose proudest feature is **not calling people**.

This Python module fits in front of a dialer like a very strict receptionist: it checks the requested mode, destination, limits and policy, then returns a decision and reason. It doesn't get a commission for letting extra calls through.

**Status: a small, stateless policy core extracted and rewritten from private experiments.** Python 3.10+, with no third-party runtime or test dependencies. It makes decisions; it never contacts a telephony provider.

## Try a refusal locally

From the repository root, run the tests and open Python with the source on its import path.

Linux/macOS:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
PYTHONPATH=src python
```

Windows PowerShell:

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
python
```

Paste this into the Python prompt. `demo-self` is a synthetic destination string; there is no phone behind it.

```python
from dataclasses import replace
from sales_call_guard import CallRequest, decide

request = CallRequest(
    mode="self_call",
    destination="demo-self",
    self_calls_enabled=True,
    allowed_self_numbers={"demo-self"},
)
print(decide(request))
print(decide(replace(request, on_dnc=True)))
print(decide(replace(request, daily_count=1)))
```

Expected output:

```text
Decision(allowed=True, reason='self_call_allowed')
Decision(allowed=False, reason='destination_is_suppressed')
Decision(allowed=False, reason='daily_limit_reached')
```

No API key, consent record, or real number is needed to exercise these local rules.

## The robot's very short guest list

Every request is checked first for sensitive-data flags, suppressed destinations, and the daily cap. **Any failure stops the request**, regardless of mode.

| Mode | Conditions |
| --- | --- |
| `self_call` | Self-tests enabled; exact destination on the self-call allowlist |
| `live_prospect` | Global and live switches enabled; application-policy approval and disclosure enabled |
| Anything else | Reject with `unknown_call_mode` after the universal checks |

The self-call allowlist is copied into an immutable set. Editing the original list afterwards doesn't turn an unauthorized number into “oh, that one was always there.”

Approval cannot bypass suppression or daily limits. An application setting named `approved` is **not legal consent or compliance certification**.

## What the caller must supply

`contains_phi`, `on_dnc`, disclosure state, and counters are inputs supplied by the calling application. This module does not detect sensitive data, look up suppression lists, verify a disclosure was spoken, or increment a daily counter. Each decision uses a snapshot; coordinating concurrent requests and reserving quota belong to the application.

The policy flags must be actual booleans: the string `"false"` is rejected, not treated as a truthy switch. Counters must be non-negative integers; `daily_limit=0` denies every request. Destination strings are checked for blank input and compared literally with the self-call allowlist. This module does not normalize or validate telephone numbers.

Follow [models](src/sales_call_guard/models.py), [hard/mode gates](src/sales_call_guard/gates.py), [dispatch](src/sales_call_guard/policy.py), [tests](tests/), and the [rejection cases](docs/verification.md).

## No dial tone here

There is no telephony provider, number list, contact database, campaign workflow, or outbound calling. The module supplies a decision contract; any real application must implement additional policy, consent, and transport checks.

You can make the caller persuasive later. First make sure it knows how to take no for an answer. [Security](SECURITY.md) · [provenance](PROVENANCE.md).
