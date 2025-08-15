from django.shortcuts import render ,get_object_or_404
# to handle the error
from django.http import Http404

# Create your views here.
from .models import BlogPost

#Get-> return  object
#filter->return [] of objects

def blogPostDetails_Page(request,slug):
# this is hiw we get data from DB 
# using classname(objcetname).objects.get(attribute="value")
    

    # obj=BlogPost.objects.get(id=id_post)
    
    
    #obj=get_object_or_404(BlogPost,slug=slug)
    queryset=BlogPost.objects.get(slug=slug)
    template_name='blogPost_Details.html'

    # "object":obj we associtaed the returned object in variable named object 
    context={"object":queryset,"title":"detail_Page"}
    return render(request,template_name,context)



#CRUD
#GET
def blog_post_list_view(request):
    template_name="blogPost_List.html"
    context={'object':[]}
    return (request,template_name,context)


#GET
def blog_post_retreive_view(request,slug):
    
    queryset=BlogPost.objects.get(slug=slug)
    template_name='blogPost_Details.html'

    # "object":obj we associtaed the returned object in variable named object 
    context={"object":queryset,"title":"detail_Page"}
    return (request,template_name,context)

#POST

def blog_post_create_view(request):
    #we will use a form
    template_name="blogPost_create.html" 
    context={'form':None}
    return (request,template_name,context)

#UPDATE

def blog_post_update_view(request):
    queryset=BlogPost.objects.get(slug=slug)
    template_name='blogPost_Details.html'

    # "object":obj we associtaed the returned object in variable named object 
    context={"object":queryset,"form":None}
    return (request,template_name,context)

#DELETE
def blog_post_delete_view(request):
    queryset=BlogPost.objects.get(slug=slug)
    template_name='blogPost_Details.html'

    # "object":obj we associtaed the returned object in variable named object 
    context={"object":queryset,"title":"detail_Page"}
    return (request,template_name,context)