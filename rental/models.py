from django.db import models
"""
Property model representing a rental property listing.
Attributes:
    owner (ForeignKey): Reference to the User who owns the property
    title (CharField): The name/title of the property (max 200 characters)
    location (CharField): The location/address of the property (max 200 characters)
    price (IntegerField): The rental price of the property
    description (TextField): Detailed description of the property
    image (ImageField): Main image of the property, uploaded to 'property_images/' directory
    is_approved (BooleanField): Indicates if the property has been approved (default: False)
    views (IntegerField): Counter for the number of times the property has been viewed (default: 0)
Methods:
    __str__: Returns the title of the property
"""
from django.contrib.auth.models import User

class Property(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    price = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to='property_images/')
    is_approved = models.BooleanField(default=False)
    views = models.IntegerField(default=0)

    def __str__(self):
        return self.title

class Message(models.Model):

    sender = models.ForeignKey(User, related_name='sender', on_delete=models.CASCADE)
    receiver = models.ForeignKey(User, related_name='receiver', on_delete=models.CASCADE)

    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)


class Booking(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    property = models.ForeignKey(Property, on_delete=models.CASCADE)

    check_in = models.DateField()
    check_out = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)


class Review(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    property = models.ForeignKey(Property, on_delete=models.CASCADE)

    rating = models.IntegerField()

    comment = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.comment


class ChatMessage(models.Model):

    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sender_user')

    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='receiver_user')

    message = models.TextField()

    timestamp = models.DateTimeField(auto_now_add=True)


class Favorite(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    property = models.ForeignKey(Property, on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)

class VisitBooking(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    property = models.ForeignKey(Property, on_delete=models.CASCADE)

    visit_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)
    is_approved = models.BooleanField(default=False)
        
    # Remove the duplicate Message model definition below, as it already exists above.
class PropertyImage(models.Model):

    property = models.ForeignKey(Property, on_delete=models.CASCADE)

    image = models.ImageField(upload_to='property_gallery/')

    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)