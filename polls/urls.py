from django.contrib.auth import views as auth_views
from django.urls import path

from . import views
from .forms import LemmyPasswordResetForm

urlpatterns = [
    path("signup", views.signup, name="signup"),

    path("signup/done", views.signup_done, name="signup_done"),

    path("signup/status", views.signup_status, name="signup_status"),

    path("policies/", views.policies, name="policies"),

    path("polls/<int:category_id>/", views.category_poll, name="category_poll"),

    path(
        "logout/",
        auth_views.LogoutView.as_view(next_page="home_login"),
        name="logout",
    ),

    # Password reset
    path(
        "password-reset/",
        auth_views.PasswordResetView.as_view(
            form_class=LemmyPasswordResetForm,
            template_name="registration/password_reset_form.html",
        ),
        name="password_reset",
    ),
    path(
        "password-reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="registration/password_reset_done.html",
        ),
        name="password_reset_done",
    ),
    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="registration/password_reset_confirm.html",
        ),
        name="password_reset_confirm",
    ),
    path(
        "reset/done/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="registration/password_reset_complete.html",
        ),
        name="password_reset_complete",
    ),

    # Password change
    path(
        "password-change/",
        auth_views.PasswordChangeView.as_view(
            template_name="registration/password_change_form.html",
        ),
        name="password_change",
    ),
    path(
        "password-change/done/",
        auth_views.PasswordChangeDoneView.as_view(
            template_name="registration/password_change_done.html",
        ),
        name="password_change_done",
    ),

    # Results
    path("results/", views.results, name="user_polls_results"),

    path("results-md/", views.results_md, name="results_md"),

    path("history/", views.history, name="user_polls_history"),

    path("full-history/", views.full_history, name="full_polls_history"),

    path("robots.txt", views.robots_txt),
]
