# AI Sales Call Guard

A Python decision function for a dialer. Give it a proposed call and the policy state, and it returns **allow** or **deny** with a reason. Its most useful feature is sometimes letting the phone stay quiet.

## Try a refusal locally

With Git and Python 3.10+, run the local example. It uses only the standard library.

```sh
git clone https://github.com/Niyam-Paneru/ai-sales-call-guard.git
cd ai-sales-call-guard/src
python -m sales_call_guard.demo
```

The same synthetic destination goes through three cases. The demo never dials it.

| Request | Result |
| --- | --- |
| An enabled self-test to an allowlisted destination | `self_call_allowed` |
| The destination is on the suppression list | `destination_is_suppressed` |
| The daily count has reached the cap | `daily_limit_reached` |

[Read the complete example](src/sales_call_guard/demo.py) · [Decision function](src/sales_call_guard/policy.py)

## Where the policy ends

Suppression, sensitive-data flags and the daily limit are checked before the mode-specific rules. Self-tests require an exact allowlist match. Live requests additionally require the live switches, application-policy approval and disclosure flag.

Your application supplies accurate flags and counters, handles consent, reserves quota across concurrent requests, and owns any telephony integration. The function evaluates a snapshot. A setting named `approved` can’t tell you what someone actually agreed to.

[Request model](src/sales_call_guard/models.py) · [Mode checks](src/sales_call_guard/gates.py) · [Run the tests](docs/verification.md) · [Security notes](SECURITY.md)
