# Uncomment the required imports before adding the code

# from django.shortcuts import render
# from django.http import HttpResponseRedirect, HttpResponse
# from django.contrib.auth.models import User
# from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import logout
from django.contrib.auth.models import User
# from django.contrib import messages
# from datetime import datetime

from django.http import JsonResponse
from django.contrib.auth import login, authenticate
import logging
import json
from django.views.decorators.csrf import csrf_exempt
# from .populate import initiate


# Get an instance of a logger
logger = logging.getLogger(__name__)


# Create your views here.
@csrf_exempt
def register_user(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST method required"}, status=405)

    try:
        data = json.loads(request.body)

        username = data.get("username", "").strip()
        first_name = data.get("firstName", "").strip()
        last_name = data.get("lastName", "").strip()
        email = data.get("email", "").strip()
        password = data.get("password", "")

        if not all([username, first_name, last_name, email, password]):
            return JsonResponse({"error": "All fields are required"}, status=400)

        if User.objects.filter(username=username).exists():
            return JsonResponse({"error": "Username already exists"}, status=400)

        if User.objects.filter(email=email).exists():
            return JsonResponse({"error": "Email already exists"}, status=400)

        user = User.objects.create_user(
            username=username,
            first_name=first_name,
            last_name=last_name,
            email=email,
            password=password
        )

        return JsonResponse({
            "message": "Registration successful",
            "user": user.username
        }, status=201)

    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

# Create a `login_request` view to handle sign in request
@csrf_exempt
def login_user(request):
    # Get username and password from request.POST dictionary
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']
    # Try to check if provide credential can be authenticated
    user = authenticate(username=username, password=password)
    data = {"userName": username}
    if user is not None:
        # If user is valid, call login method to login current user
        login(request, user)
        data = {"userName": username, "status": "Authenticated"}
    return JsonResponse(data)

@csrf_exempt
def logout_request(request):
    logout(request)
    return JsonResponse({
        "userName": "",
        "status": "Logged out"
    })

# Create a `registration` view to handle sign up request
# @csrf_exempt
# def registration(request):
# ...

# # Update the `get_dealerships` view to render the index page with
# a list of dealerships
# def get_dealerships(request):
# ...

# Create a `get_dealer_reviews` view to render the reviews of a dealer
# def get_dealer_reviews(request,dealer_id):
# ...

# Create a `get_dealer_details` view to render the dealer details
# def get_dealer_details(request, dealer_id):
# ...

# Create a `add_review` view to submit a review
# def add_review(request):
# ...


from .restapis import get_request, post_review


def get_dealerships(request, state=None):
    if state and state.lower() != "all":
        result = get_request(f"fetchDealers/{state}")
    else:
        result = get_request("fetchDealers")

    if result is None:
        return JsonResponse({
            "status": 500,
            "dealers": [],
            "error": "Unable to retrieve dealers"
        }, status=500)

    return JsonResponse({
        "status": 200,
        "dealers": result
    })
def get_cars(request):
    cars = get_request("fetchCars")

    if cars is None:
        return JsonResponse({
            "status": 500,
            "CarModels": []
        }, status=500)

    car_models = []
    seen = set()

    for car in cars:
        make = car.get("make")
        model = car.get("model")

        if make and model:
            key = (make, model)

            if key not in seen:
                seen.add(key)
                car_models.append({
                    "CarModel": model,
                    "CarMake": make
                })

    return JsonResponse({
        "status": 200,
        "CarModels": car_models
    })
def get_dealer_details(request, dealer_id):
    dealer = get_request(f"fetchDealer/{dealer_id}")

    if dealer is None:
        return JsonResponse({
            "status": 500,
            "error": "Unable to retrieve dealer"
        }, status=500)

    return JsonResponse({
        "status": 200,
        "dealer": dealer
    })


def get_dealer_reviews(request, dealer_id):
    reviews = get_request(f"fetchReviews/dealer/{dealer_id}")

    if reviews is None:
        return JsonResponse({
            "status": 500,
            "reviews": []
        }, status=500)

    return JsonResponse({
        "status": 200,
        "reviews": reviews
    })

@csrf_exempt
def add_review(request):
    if request.method != "POST":
        return JsonResponse({
            "status": 405,
            "message": "Method not allowed"
        }, status=405)

    try:
        data = json.loads(request.body.decode("utf-8"))

        result = post_review(data)

        if result is None:
            return JsonResponse({
                "status": 500,
                "message": "Unable to submit review"
            }, status=500)

        return JsonResponse({
            "status": 200,
            "response": result
        })

    except json.JSONDecodeError:
        return JsonResponse({
            "status": 400,
            "message": "Invalid JSON data"
        }, status=400)

    except Exception as error:
        logger.exception("Error submitting review")
        return JsonResponse({
            "status": 500,
            "message": str(error)
        }, status=500)
