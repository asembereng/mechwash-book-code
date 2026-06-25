Web Process (Django/Gunicorn)
    |
    |-- task.delay(args)  --> [Redis Broker: queue]
                                     |
                    Celery Worker picks up task
                                     |
                    Worker executes task, stores result in Redis
                                     |
                    Celery Beat (scheduler) adds periodic tasks to queue
