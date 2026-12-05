from django.shortcuts import render

from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404
from django.views.generic import TemplateView, FormView
from django.urls import reverse_lazy, reverse
from .models import ticket, Ticketmessage
from .forms import ticketCreateForm, TicketReplyForm

class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'tickets/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        tickets = ticket.objects.all() if user.is_admin() else ticket.objects.filter(customer=user)
        context['tickets'] = tickets.order_by('-created_at')
        context['open_tickets'] = tickets.filter(status='open').count()
        context['in_progress_tickets'] = tickets.filter(status='in_progress').count()
        context['closed_tickets'] = tickets.filter(status='closed').count()
        return context


class TicketCreateView(LoginRequiredMixin, FormView):
    template_name = 'tickets/ticket_create.html'
    form_class = ticketCreateForm
    success_url = reverse_lazy('tickets:dashboard')

    def form_valid(self, form):
        created_ticket = form.save(commit=False)
        created_ticket.customer = self.request.user
        created_ticket.save()
        Ticketmessage.objects.create(
            ticket=created_ticket,
            sender=self.request.user,
            bodyText=form.cleaned_data['Message']
        )
        return super().form_valid(form)


class TicketDetailView(LoginRequiredMixin, FormView):
    template_name = 'tickets/ticket_detail.html'
    form_class = TicketReplyForm

    def get_ticket(self):
        user = self.request.user
        if user.is_admin():
            return get_object_or_404(ticket, pk=self.kwargs['pk'])
        return get_object_or_404(ticket, pk=self.kwargs['pk'], customer=user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        ticket = self.get_ticket()
        context['ticket'] = ticket
        context['messages'] = ticket.messages.select_related('sender')
        return context

    def form_valid(self, form):
        ticket = self.get_ticket()
        if ticket.status == 'closed':
            form.add_error(None, "You cannot reply to a closed ticket.")
            return self.form_invalid(form)
        
        reply = form.save(commit=False)
        reply.ticket = ticket
        reply.sender = self.request.user
        reply.save()

        # تغییر خودکار وضعیت تیکت وقتی پشتیبان پاسخ می‌دهد
        if self.request.user.is_admin() and ticket.status == 'open':
            ticket.status = 'in_progress'
            ticket.save()
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('tickets:ticket_detail', kwargs={'pk': self.kwargs['pk']})