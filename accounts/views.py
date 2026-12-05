from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import FormView
from django.contrib.auth import login
from .forms import CustomUserCreationForm


class RegisterView(FormView):
    template_name = 'accounts/register.html'
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('tickets:dashboard')

    def form_valid(self, form):
        user = form.save(commit=False)
        user.role = 'customer'  # Set the default role to 'customer'
        user.save()
        login(self.request, user)  # Log the user in after registration
        return super().form_valid(form)