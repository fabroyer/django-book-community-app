from itertools import chain

from django.shortcuts import render, redirect
from .models import Review, Ticket, UserFollows
from django.contrib.auth.decorators import login_required
from .forms import TicketForm, ReviewForm
from django.contrib.auth.models import User
from django.db.models import Q
from django import template
from django.db.models import CharField, Value


@login_required
def home(request):
    """
    Home page that displays all tickets and reviews from the user and followed users.

    Parameters:
        request: HTTP request object, containing all request information.

    Returns:
        Renders HTTP response containing the HTML page template and context data.
    """

    followed = request.user.following.all()
    following_list = [userfollow.followed_user for userfollow in followed]
    reviews = Review.objects.filter(
        Q(user__in=following_list) | Q(user=request.user))
    reviews = reviews.annotate(content_type=Value("Review", CharField()))
    print(reviews)
    tickets = Ticket.objects.filter(
        Q(user__in=following_list) | Q(user=request.user))
    tickets = tickets.annotate(content_type=Value("Ticket", CharField()))
    print(tickets)

    reviews_and_tickets = sorted(
        chain(reviews, tickets),
        key=lambda instance: instance.time_created,
        reverse=True
    )
    print(reviews_and_tickets)
    context = {
        'reviews_and_tickets': reviews_and_tickets,
    }
    return render(request, 'critical/home.html', context=context)


@login_required
def add_ticket(request):
    """
    Create a new ticket, requesting the creation of a review.

    Parameters:
        request: HTTP request object, containing all request information.

    Returns:
        Renders HTTP response containing the HTML page template and context form.
    """

    form = TicketForm()
    if request.method == 'POST':
        form = TicketForm(request.POST, request.FILES)
        if form.is_valid():
            # Create a new “Ticket” and save it to the database
            # commit=False creates the object without saving it to the database
            ticket = form.save(commit=False)
            ticket.user = request.user
            ticket.save()
            return redirect('home')

    return render(request,
            'critical/add_ticket.html',
            {'form': form})


@login_required
def add_review(request, ticket_id):
    """
    Create a new review from an existing ticket.

    Parameters:
        request: HTTP request object, containing all request information.
        ticket_id: ID of the ticket from which a review will be created.

    Returns:
        Renders HTTP response containing the HTML page template and context data.
    """

    form = ReviewForm()
    ticket = Ticket.objects.get(id=ticket_id)
    if ticket.review_set.exists():
        return redirect('home')
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            # créer une nouvelle « Review » et la sauvegarder dans la db
            review = form.save(commit=False)
            review.user = request.user
            review.ticket = ticket
            review.save()
            return redirect('home')

    return render(request,
            'critical/add_review.html',
            {'form': form, 'ticket': ticket})


@login_required
def add_ticket_and_review(request):
    """
    Create a new ticket and at the same time a new review for this ticket.

    Parameters:
        request: HTTP request object, containing all request information.

    Returns:
        Renders HTTP response containing the HTML page template and context data.
    """

    ticket_form = TicketForm()
    review_form = ReviewForm()

    if request.method == 'POST':
        ticket_form = TicketForm(request.POST, request.FILES)
        review_form = ReviewForm(request.POST)
        if ticket_form.is_valid() and review_form.is_valid():
            ticket = ticket_form.save(commit=False)
            ticket.user = request.user
            ticket.save()

            review = review_form.save(commit=False)
            review.user = request.user
            review.ticket = ticket
            review.save()
            return redirect('home')

    return render(request,
            'critical/add_ticket_and_review.html',
            {'ticket_form': ticket_form, 'review_form': review_form})


@login_required
def ticket_list(request):
    """
    Display all tickets and reviews from the user, with the option to update or delete them.

    Parameters:
        request: HTTP request object, containing all request information.

    Returns:
        Renders HTTP response containing the HTML page template and context data.
    """

    reviews = Review.objects.filter(user=request.user)
    reviews = reviews.annotate(content_type=Value("Review", CharField()))
    tickets = Ticket.objects.filter(user=request.user)
    tickets = tickets.annotate(content_type=Value("Ticket", CharField()))

    reviews_and_tickets = sorted(
        chain(reviews, tickets),
        key=lambda instance: instance.time_created,
        reverse=True
    )
    return render(request,
                  'critical/posts.html',
                  {'reviews_and_tickets': reviews_and_tickets})


def review_list(request):
    reviews = Review.objects.all()
    return render(request,
                  'critical/posts.html',
                  {'reviews': reviews})


def review_detail(request, review_id):
    review = Review.objects.get(id=review_id)
    return render(request,
                  'critical/posts.html',
                  {'review': review})


@login_required
def update_ticket(request, id):
    """
    Update an existing ticket.

    Parameters:
        request: HTTP request object, containing all request information.
        id: ID of the ticket to update.

    Returns:
        Renders HTTP response containing the HTML page template and context data.
    """

    ticket = Ticket.objects.get(id=id)
    form = TicketForm(instance=ticket)

    if request.method == 'POST':
        form = TicketForm(request.POST, request.FILES, instance=ticket)
        if form.is_valid():
            form.save()
            return redirect('posts')

    return render(request,
                'critical/update_ticket.html',
                {'form': form})


@login_required
def update_review(request, id):
    """
    Update an existing review.

    Parameters:
        request: HTTP request object, containing all request information.
        id: ID of the review to update.

    Returns:
        Renders HTTP response containing the HTML page template and context data.
    """

    review = Review.objects.get(id=id)
    form = ReviewForm(instance=review)

    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=review)
        if form.is_valid():
            form.save()
            return redirect('posts')

    return render(request,
                'critical/update_review.html',
                {'form': form, 'review': review})


@login_required
def delete_ticket(request, id):
    """
    Delete an existing ticket.

    Parameters:
        request: HTTP request object, containing all request information.
        id: ID of the ticket to delete.

    Returns:
        Renders HTTP response containing the HTML page template and context data.
    """

    ticket = Ticket.objects.get(id=id)

    if request.method == 'POST':
        ticket.delete()
        return redirect('home')
    return render(request,
                    'critical/delete_ticket.html',
                    {'ticket': ticket})


@login_required
def delete_review(request, id):
    """
    Delete an existing review.

    Parameters:
        request: HTTP request object, containing all request information.
        id: ID of the review to delete.

    Returns:
        Renders HTTP response containing the HTML page template and context data.
    """

    review = Review.objects.get(id=id)
    if request.method == 'POST':
        review.delete()
        return redirect('home')

    return render(request,
                    'critical/delete_review.html',
                    {'review': review})


@login_required
def follow(request):
    """
    Display all users followed by and following the user, with the option to follow or unfollow them.

    Parameters:
        request: HTTP request object, containing all request information.

    Returns:
        Renders HTTP response containing the HTML page template.
    """

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'follow':
            username = request.POST.get('username')
            # Retrieve the user using filter
            user = User.objects.filter(username=username).first()

            if user:
                if user != request.user:
                    # 'followed_user=user' is the target user to follow, 'request.user' is the current user
                    userfollow = UserFollows(user=request.user, followed_user=user)
                    userfollow.save()
        elif action == 'unfollow':
            id = request.POST.get('id')
            userfollow = UserFollows.objects.get(id=id)
            userfollow.delete()
    return render(request,
                  'critical/follow.html')

