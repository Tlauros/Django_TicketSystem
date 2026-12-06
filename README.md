# Support Desk — Django Ticketing System

A clean, role-based customer support ticketing system built with **Django** and **Bootstrap 5**. Customers can submit support tickets and track their status, while admins/support agents can view all tickets, reply to conversations, and automatically move open tickets into progress.

## Features

- **Role-Based Access Control (`CustomUser`)**: Distinct `Customer` and `Admin` roles built on Django's `AbstractUser`.
- **Interactive Dashboard**: Displays ticket statistics (Open, In Progress, Closed) and filters visible tickets based on user role.
- **Ticket Creation & Priority Levels**: Customers can create tickets with priority levels (`Low`, `Medium`, `High`, `Urgent`) and an initial message.
- **Threaded Messaging**: Full conversation history per ticket ordered chronologically, with reply support for both customers and admins.
- **Automatic Status Transition**: When an admin replies to an `Open` ticket, its status automatically updates to `In Progress`. Replies are disabled on `Closed` tickets.
- **Authentication System**: Built-in registration, login, and logout flows with `LoginRequiredMixin` protection.
- **Django Admin Integration**: Manage users, roles, tickets, and messages directly from the admin panel.

## Tech Stack

- **Backend**: Python, Django (Class-Based Views: `TemplateView`, `FormView`)
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Database**: SQLite (default for development)

## Project Structure

```text
system-ticket/
├── accounts/          # CustomUser model, authentication views, forms & admin
├── config/            # Project settings and root URL configuration
├── static/            # Custom CSS stylesheets
├── templates/         # Base layout, accounts, and ticket HTML templates
├── tickets/           # Ticket & TicketMessage models, views, forms & URLs
├── manage.py
└── requirements.txt
