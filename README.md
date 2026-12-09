# AI Sales Call Guard

A demo of an AI dialer in which absolutely nobody has to pick up the phone.

Give this Python function a proposed call and the current policy. It tells the dialer whether the call is allowed and gives a reason. The example runs locally with a synthetic destination.

**[Try the three call requests](RUN.md#try-a-refusal-locally)** · [Read the decision function](src/sales_call_guard/policy.py)

Start with an allowed self-test. Put that number on the suppression list and the decision flips. Restore it, use up the daily quota, and the same number gets a different refusal.
