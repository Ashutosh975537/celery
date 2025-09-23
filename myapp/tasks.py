from celery import shared_task
from time import sleep
from celeryProject import celery_app

# @celery_app.task
# def sub(x , y):
#     sleep(10)
#     return (x - y) 

@shared_task
def sub(x , y):
    sleep(10)
    return x - y 

@shared_task
def clear_session_cache(id):
    print(f"Session Chache cleared : {id}")
    return id

