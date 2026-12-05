from django import forms
from .models import ticket, Ticketmessage


class ticketCreateForm(forms.ModelForm):
    Message = forms.CharField(required=True, widget=forms.Textarea)
    class Meta:
        model = ticket
        fields = ['title', 'priority']

class TicketReplyForm(forms.ModelForm):
    class Meta:
        model = Ticketmessage
        fields = ['bodyText']
        widgets = {
            'bodyText': forms.Textarea(attrs={'rows': 4, 'cols': 40, 'class': 'form-control', 'placeholder': 'Enter your reply here...'}),
        }
