# Django Book Review Community App

## Overview

This project is a Django web application that allows users to publish and browse book reviews.
It is built using Python and the Django framework.

The project was completed as part of the OpenClassrooms Python Developer program.

## Features

- User registration and authentication system
- Create, edit, and delete book reviews
- Browse and view reviews from other users
- Follow other users and interact with the community
- Basic permission system for content management
- MVT-based Django architecture

## Tech Stack

- Python
- Django
- SQLite
- HTML / CSS


## Installation

### Clone the Repository

- `git clone https://github.com/fabroyer/django-book-community-app.git`
- `cd django-book-community-app`

### Create and Activate Virtual Environment

Windows:
```bash
python -m venv env
env\Scripts\activate
```

Mac/Linux:
```bash
python -m venv env
source env/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

### Run the Development Server

```bash
python manage.py runserver
```

Open in browser: `http://127.0.0.1:8000/`

### Default Credentials

A demo account is provided for local testing.

- Username: admin
- Password: admin

### Available Routes

Create a new user account: `http://127.0.0.1:8000/register/`
Django administration panel: `http://127.0.0.1:8000/admin/`

### Application Overview

This Django web application enables users to create and request book reviews, follow other users, and interact with a community through shared reviews and requests.
Users can also edit or delete their own reviews.
