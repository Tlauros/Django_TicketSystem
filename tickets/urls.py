from django.urls import path
from .views import DashboardView, TicketCreateView, TicketDetailView
app_name = 'tickets'   ### jayi ke bekhad taraf link bezare injori menivise :  <a href="{% url 'tickets:ticket_create' %}"
urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),
    path('create/', TicketCreateView.as_view(), name='ticket_create'),
    path('<int:pk>/', TicketDetailView.as_view(), name='ticket_detail'),
]
