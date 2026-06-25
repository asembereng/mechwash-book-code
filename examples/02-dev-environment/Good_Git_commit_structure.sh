# One-line summary (imperative mood, max 72 chars)
Add tenant-scoped availability check to booking service

# Blank line, then detail if needed
# Explain the problem being solved, not the solution.
# The code shows the solution; the message shows the reason.

Availability was previously checked without filtering by tenant_id,
allowing a booking to incorrectly block time slots in other shops.
