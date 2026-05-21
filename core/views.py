from django.shortcuts import render, redirect, get_object_or_404
from .models import Event, Session, Registration
from .forms import EventForm, SessionForm, RegistrationForm
from django.contrib.auth.decorators import login_required

from openai import OpenAI
from django.conf import settings

client = OpenAI(api_key=settings.LLM_API_KEY)


def home(request):
    events = Event.objects.all()
    sessions = Session.objects.all()
    registrations = Registration.objects.all()

    for session in sessions:
        session.registered_count = Registration.objects.filter(session=session).count()
        session.remaining_seats = session.capacity - session.registered_count

    return render(request, 'core/index.html', {
        'events': events,
        'sessions': sessions,
        'registrations': registrations,
    })


@login_required
def create_event(request):
    if request.method == 'POST':
        form = EventForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = EventForm()

    return render(request, 'core/create_event.html', {
        'form': form
    })


@login_required
def edit_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    if request.method == 'POST':
        form = EventForm(request.POST, instance=event)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = EventForm(instance=event)

    return render(request, 'core/create_event.html', {
        'form': form
    })


@login_required
def delete_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    if request.method == 'POST':
        event.delete()
        return redirect('/')

    return render(request, 'core/delete_event.html', {
        'event': event
    })


@login_required
def create_session(request):
    if request.method == 'POST':
        form = SessionForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = SessionForm()

    return render(request, 'core/create_session.html', {
        'form': form
    })


@login_required
def edit_session(request, session_id):
    session = get_object_or_404(Session, id=session_id)

    if request.method == 'POST':
        form = SessionForm(request.POST, instance=session)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = SessionForm(instance=session)

    return render(request, 'core/create_session.html', {
        'form': form
    })


@login_required
def delete_session(request, session_id):
    session = get_object_or_404(Session, id=session_id)

    if request.method == 'POST':
        session.delete()
        return redirect('/')

    return render(request, 'core/delete_session.html', {
        'session': session
    })


@login_required
def create_registration(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.cleaned_data['user']
            session = form.cleaned_data['session']
            registration_count = Registration.objects.filter(
                session=session
            ).count()


            exists = Registration.objects.filter(
                user=user,
                session=session,
            ).exists()

            if registration_count >= session.capacity:
                form.add_error(None, 'Session is full.')

            elif exists:
                form.add_error(None, 'This user is already registered for this session.')
            else:
                form.save()
                return redirect('/')

    else:
        form = RegistrationForm()

    return render(request, 'core/create_registration.html', {
        'form': form,
    })


@login_required
def edit_registration(request, registration_id):
    registration = get_object_or_404(Registration, id=registration_id)

    if request.method == 'POST':
        form = RegistrationForm(request.POST, instance=registration)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = RegistrationForm(instance=registration)

    return render(request, 'core/create_registration.html', {
        'form': form,
    })


@login_required
def delete_registration(request, registration_id):
    registration = get_object_or_404(Registration, id=registration_id)

    if request.method == 'POST':
        registration.delete()
        return redirect('/')

    return render(request, 'core/delete_registration.html', {
        'registration': registration,
    })



#test
# Use OpenAI API to recommend suitable sessions
@login_required
def ai_test(request):
    answer = ""
    user_input = ""

    # Handle user input from form submission
    if request.method == "POST":
        user_input = request.POST.get("user_input", "")

        # Get all sessions from database
        sessions = Session.objects.all()
        session_text = ""

        # Convert session data into text for AI prompt
        for session in sessions:
            session_text += f"Title: {session.title}, Speaker: {session.speaker}, Start time: {session.start_time}, Event: {session.event.title}\n"

        prompt = f"""
        You are an AI assistant for EventNow.

        The user is looking for a suitable session.
        User interest: {user_input}

        Available sessions:
        {session_text}

        Recommend the most suitable session and explain the reason in 2-3 simple sentences.
        Return plain text only. Do not use markdown symbols like **.
        If no suitable session exists, say that politely.
        """

        # Send prompt to OpenAI model
        response = client.chat.completions.create(
            model="gpt-5.4-mini",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        # Extract AI response text
        answer = response.choices[0].message.content

    # Return result to webpage
    return render(request, 'core/ai_test.html', {
        'answer': answer,
        'user_input': user_input
    })