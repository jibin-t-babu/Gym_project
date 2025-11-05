from .models import *


def member_created_or_updated(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            title="New member is added",
            message=f"A new member '{instance.name}' has joined the gym."
        )
    else:
        Notification.objects.create(
            title="Member is updated",
            message=f"Member '{instance.name}' details are updated"
        )
