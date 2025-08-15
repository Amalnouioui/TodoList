from django.http import HttpResponse
from django.shortcuts import render
from django.template.loader import get_template
  #here i have to use render to render the html page which is my template (home.html) in the request when its asled in the url amal/
def home_page(request):
    amal='Home'
    return render(request,'home.html',{"world":amal})



def about_us(request):
     
     template='about.html'
     content={"choose":"there its about us page","title":"aboutus"}
     return render(request,template,content)
  
#so we can render other things not only html pages like this
def example_page(request):
    #so using this we rendered a string but how we can render a htmltitle template ?
    #1-we import get_template
    content ={"world":"its about us page","my_list":[1,2,3,4,5,6,7,8,9]}
    template_name ="contact.html"
    template_obj =get_template(template_name)
    return HttpResponse(template_obj.render(content)) 
