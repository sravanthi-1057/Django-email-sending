from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings

# CONTACT FORM (SMTP)
def contact_view(request):
    if request.method == "POST":
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,      # from
            [settings.EMAIL_HOST_USER],    # to (you)
            fail_silently=False,
        )

        return render(request, "contact.html", {"success": True})

    return render(request, "contact.html")


# CONTACT INFO PAGE
def contact_info(request):
    return render(request, "contact_info.html")