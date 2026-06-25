# .delay() -- most common, passes positional arguments
generate_invoice_pdf.delay(str(work_order.id))

# .apply_async() -- more control over timing and routing
generate_invoice_pdf.apply_async(
    args=[str(work_order.id)],
    countdown=10,          # wait 10 seconds before running
    queue="priority",      # put it on a specific queue
    expires=3600,          # discard if not picked up in 1 hour
)

# Chaining tasks (task2 runs after task1 succeeds)
from celery import chain
chain(
    generate_invoice_pdf.s(str(order.id)),
    send_invoice_email.s(str(order.id)),
).delay()

# Wait for result (rarely needed; blocks the caller)
result = generate_invoice_pdf.delay(str(order.id))
pdf_path = result.get(timeout=30)   # blocks up to 30s
