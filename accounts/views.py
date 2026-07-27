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
            request.session["user_id"] = user.id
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
        user = Users.objects.get(username=username)
        request.session["user_id"] = user.id

        return redirect("dashboard")

    return render(request, "signup.html")


def dashboard_view(request):
    user = Users.objects.get(id=request.session.get("user_id"))
    expenses = Expense.objects.filter(user=user).order_by("-date")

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
        user = Users.objects.get(id=request.session.get("user_id"))
        Expense.objects.create(
            user=user,
            amount=request.POST.get("amount"),
            date=request.POST.get("date"),
            description=request.POST.get("description"),
            category=request.POST.get("category"),
        )

    return redirect("dashboard")


def logout_view(request):
    request.session.flush()
    return redirect("login")
