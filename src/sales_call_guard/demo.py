"""Run a synthetic self-call through three policy decisions."""

from dataclasses import replace

from . import CallRequest, decide


def main() -> None:
    request = CallRequest(
        mode="self_call",
        destination="demo-self",
        self_calls_enabled=True,
        allowed_self_numbers={"demo-self"},
    )
    for label, case in [
        ("Allowlisted self-call", request),
        ("Suppressed destination", replace(request, on_dnc=True)),
        ("Daily cap reached", replace(request, daily_count=1)),
    ]:
        decision = decide(case)
        verdict = "ALLOW" if decision.allowed else "DENY"
        print(f"{label}: {verdict} ({decision.reason})")


if __name__ == "__main__":
    main()
