# from django.shortcuts import render
# from django.http import HttpResponse

# # This is called an view and its need not be same as application name
# def members(request):
#     return HttpResponse("Hello world!")


from django.http import HttpResponse
from django.template import loader

def members(request):
  template = loader.get_template('myfirst.html')
  return HttpResponse(template.render())