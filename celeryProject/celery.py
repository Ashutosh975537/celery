import os
from time import sleep
from celery import Celery
from datetime import timedelta

# Set the default Django settings module for the 'celery' program.
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "celeryProject.settings")

app = Celery("celeryProject")

# Using a string here means the worker doesn't have to serialize
# the configuration object to child processes.
# - namespace='CELERY' means all celery-related configuration keys
#   should have a `CELERY_` prefix.
app.config_from_object("django.conf:settings", namespace="CELERY")

# Load task modules from all registered Django apps.
app.autodiscover_tasks()

# Explicitly configure the app (might help with the unpacking issue)
app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='Asia/Kolkata',
    enable_utc=True,
    worker_pool='solo',  # Important for Windows
    worker_concurrency=1,
)

# This is how we create the task
@app.task(name = "Addition_Task")
def add(x, y):
    sleep(20)
    return x + y 


# method 2 using the config thing

# app.conf.beat_schedule = {
#         'every-10-seconds': {
#         'task': 'myapp.tasks.clear_session_cache',
#         'schedule': 10.0,        # every 10 seconds
#         'args': ('1111',)        # tuple with a single argument
#     }
# }


# Method three using time delta


app.conf.beat_schedule = {
        'every-10-seconds': {
        'task': 'myapp.tasks.clear_session_cache',
        'schedule': timedelta(seconds=10.0),        # every 10 seconds
        'args': ('1111',)        # tuple with a single argument
    }
}




@app.task(bind=True)
def debug_task(self):
    print(f"Request: {self.request!r}")