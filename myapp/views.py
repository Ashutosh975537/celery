from django.shortcuts import render
from celeryProject.celery import add
from .tasks import sub
from celery.result import AsyncResult

# # Create your views here.
# def index(request):
#     print("This is index page: ")
#     # enquing task using delay
#     # result = add.delay(10,20)
    
#     result = sub.apply_async(args = (6,5))
    
#     print("The result ==========> " , result)
#     return render(request,"myapp/home.html")



# Create your views here.
# # def index(request):
#     print("This is index page: ")
#     # enquing task using delay
#     # result = add.delay(10,20)
    
#     result = sub.delay(6,5)
    
#     print("The result ==========> " , result)
# 
# return render(request,"myapp/home.html")


# function for priniting the result 
def index(request):
    result = add.delay(10,20)
    return render(request,"myapp/home.html", {'result' : result})




def about(request):
    
    print("This is contact page")
    return render(request,"myapp/about.html")

def contact(request):
    print("This is contact page")
    return render(request,"myapp/contact.html")


def check_result(request, task_id):
    # retrieving the task result using the task_id
    print("This is result page")
    
    result = AsyncResult(task_id)
    
    # print("Ready =====> " , result.ready())
    
    # print("Successful =====> " , result.successful())
    
    # print("Failed " , result.failed())
    
    
    # get blocks the execution until we get the result
    # print("Get: =============> ", result.get())
    
    
    return render(request,"myapp/result.html",{'result' : result})