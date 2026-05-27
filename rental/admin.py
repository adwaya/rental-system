from django.contrib import admin
from .models import Property
from .models import Review
from .models import ChatMessage
from .models import Favorite
from .models import Message

admin.site.register(Message)
admin.site.register(Favorite)
admin.site.register(ChatMessage)
admin.site.register(Review)
admin.site.register(Property)

