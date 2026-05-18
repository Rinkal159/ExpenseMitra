from flask import flash, redirect

def format(amount):
    return f"${amount:,.2f}"

def message_and_redirect(message, type):
    flash(message, type)
    return redirect("/")