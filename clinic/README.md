# 🏥 Queue Cure '26

A digital clinic queue management system that replaces paper tokens with real-time patient tracking.

## Problem

Many neighborhood clinics still rely on paper token slips and verbal announcements. Patients have no visibility into queue status and receptionists manually manage the waiting list.

## Solution

Queue Cure provides a digital queue management platform where:

* Receptionists can add patients instantly
* Tokens are generated automatically
* Doctors can view queue status
* Patients can track their token position
* Estimated waiting time is calculated dynamically

## Features

### Receptionist Dashboard

* Add patient
* Auto-generate token number
* Call next patient
* Queue statistics
* View all patients and statuses

### Patient Waiting Room

* Current token display
* Patients waiting count
* Estimated waiting time

### Token Tracking

* Search by token number
* Queue position
* Tokens ahead
* Estimated waiting time
* Current token being served

### Doctor Dashboard

* Current patient
* Waiting patients
* Completed patients

## Tech Stack

* Python
* Django
* SQLite
* Bootstrap 5
* Django Channels

## Queue Flow

Waiting → In Progress → Completed

## Future Improvements

* Real-time WebSocket updates
* QR code access
* SMS notifications
* Multi-doctor clinics
* Appointment scheduling

## Installation

```bash
git clone <repo-url>
cd queue-cure

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

python manage.py migrate

python manage.py runserver
```

## Demo

Queue Cure helps clinics reduce confusion, improve transparency, and provide patients with real-time visibility into their waiting status.
