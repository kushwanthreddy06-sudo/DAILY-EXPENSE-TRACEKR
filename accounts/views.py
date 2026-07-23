from django.shortcuts import render, redirect
from .models import Expense, Users
from datetime import date


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = Users.objects.filter(
            username=username,
            password=password
        ).first()

        if user:
            return redirect("dashboard")

        return render(
            request,
            "login.html",
            {"error": "Invalid username or password"}
        )

    return render(request, "login.html")


def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if Users.objects.filter(username=username).exists():
            return render(
                request,
                "signup.html",
                {"error": "User already exists"}
            )

        Users.objects.create(
            username=username,
            password=password
        )

        return redirect("dashboard")

    return render(request, "signup.html")


def dashboard_view(request):
    expenses = Expense.objects.all().order_by("-date")

    total = 0.0

    for exp in expenses:
        try:
            total += float(exp.amount)
        except:
            pass

    today = date.today()

    monthtotal = 0.0

    for exp in expenses:
        try:
            if (
                exp.date
                and exp.date.month == today.month
                and exp.date.year == today.year
            ):
                monthtotal += float(exp.amount)
        except:
            pass

    return render(
        request,
        "dashboard.html",
        {
            "expense": expenses,
            "total": total,
            "monthtotal": monthtotal,
        },
    )


def add_expense(request):
    if request.method == "POST":
        Expense.objects.create(
            amount=request.POST.get("amount"),
            date=request.POST.get("date"),
            description=request.POST.get("description"),
            category=request.POST.get("category"),
        )

    return redirect("dashboard")


def logout_view(request):
    return redirect("login")
