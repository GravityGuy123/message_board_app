from django.views.generic import ListView
from .models import Post

# Create your views here.
class HomePageView(ListView):
    model = Post
    template_name = 'pages/home.html'
    context_object_name = 'all_posts_list'