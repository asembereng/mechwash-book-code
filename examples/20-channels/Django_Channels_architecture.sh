Customer browser
    |
    |-- WebSocket connection --> Daphne (ASGI server)
                                     |
                         WorkOrderConsumer (channels consumer)
                                     |
                         Redis Channel Layer
                                     |
                     Work order status changes -->
                     channel_layer.group_send(
                         "work_order_{pk}", message
                     )
                                     |
                     Consumer sends WebSocket message
                     back to all connected browsers
