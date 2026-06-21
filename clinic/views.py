from django.shortcuts import render, redirect
from .models import Patient, ClinicSettings

from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync


def receptionist(request):

    if request.method == "POST":

        name = request.POST.get("name")

        last_patient = Patient.objects.order_by('-token_number').first()

        if last_patient:
            next_token = last_patient.token_number + 1
        else:
            next_token = 1

        Patient.objects.create(
            name=name,
            token_number=next_token
        )

        channel_layer = get_channel_layer()

        async_to_sync(channel_layer.group_send)(
            "queue_updates",
            {
                "type": "queue_update",
                "message": "patient_added"
            }
        )

        return redirect('/')

    patients = Patient.objects.all().order_by('token_number')

    current_patient = Patient.objects.filter(
        status="in_progress"
    ).first()

    waiting_count = Patient.objects.filter(
        status="waiting"
    ).count()

    completed_count = Patient.objects.filter(
        status="completed"
    ).count()

    return render(
        request,
        'clinic/receptionist.html',
        {
            'patients': patients,
            'current_patient': current_patient,
            'waiting_count': waiting_count,
            'completed_count': completed_count,
        }
    )


def call_next(request):

    current_patient = Patient.objects.filter(
        status="in_progress"
    ).first()

    if current_patient:
        current_patient.status = "completed"
        current_patient.save()

    next_patient = Patient.objects.filter(
        status="waiting"
    ).order_by('token_number').first()

    if next_patient:
        next_patient.status = "in_progress"
        next_patient.save()

    channel_layer = get_channel_layer()

    async_to_sync(channel_layer.group_send)(
        "queue_updates",
        {
            "type": "queue_update",
            "message": "next_called"
        }
    )

    return redirect('/')


def waiting_room(request):

    current_patient = Patient.objects.filter(
        status="in_progress"
    ).order_by('-token_number').first()

    if current_patient:
        current_token = current_patient.token_number
    else:
        current_token = "None"

    waiting_count = Patient.objects.filter(
        status="waiting"
    ).count()

    settings = ClinicSettings.objects.first()

    if settings:
        avg_time = settings.avg_consultation_time
    else:
        avg_time = 5

    estimated_wait = waiting_count * avg_time

    return render(
        request,
        'clinic/waiting_room.html',
        {
            'current_token': current_token,
            'waiting_count': waiting_count,
            'estimated_wait': estimated_wait,
        }
    )


def doctor_dashboard(request):

    current_patient = Patient.objects.filter(
        status="in_progress"
    ).first()

    if current_patient:
        current_token = current_patient.token_number
    else:
        current_token = "None"

    waiting_count = Patient.objects.filter(
        status="waiting"
    ).count()

    completed_count = Patient.objects.filter(
        status="completed"
    ).count()

    return render(
        request,
        'clinic/doctor_dashboard.html',
        {
            'current_token': current_token,
            'waiting_count': waiting_count,
            'completed_count': completed_count,
        }
    )


def token_lookup(request):

    patient = None
    tokens_ahead = 0
    estimated_wait = 0
    queue_position = 0
    current_token = "None"

    if request.method == "POST":

        token = request.POST.get("token")

        try:

            patient = Patient.objects.get(
                token_number=token
            )

            current_patient = Patient.objects.filter(
                status="in_progress"
            ).first()

            if current_patient:

                current_token = current_patient.token_number

                tokens_ahead = max(
                    0,
                    patient.token_number -
                    current_patient.token_number
                )

                queue_position = tokens_ahead + 1

            settings = ClinicSettings.objects.first()

            avg_time = 5

            if settings:
                avg_time = settings.avg_consultation_time

            estimated_wait = tokens_ahead * avg_time

        except Patient.DoesNotExist:

            patient = None

    return render(
        request,
        'clinic/token_lookup.html',
        {
            'patient': patient,
            'tokens_ahead': tokens_ahead,
            'estimated_wait': estimated_wait,
            'queue_position': queue_position,
            'current_token': current_token,
        }
    )