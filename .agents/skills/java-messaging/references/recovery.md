# Retries, quarantine and drain

Classify permanent payload errors separately from transient capacity and unknown outcomes. Choose one retry owner per failure class. Bound delays with jitter and an overall age limit. Avoid hot loops and unbounded local retry queues.

When quarantine is required persist sanitized failure metadata, original identity and a protected reference to the payload. Verify durable handoff before acknowledging. Restrict replay, retain ordering where required and handle repeated bad records. Stop intake, drain within the deadline and leave uncompleted work recoverable.
