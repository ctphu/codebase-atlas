from src.repo.invoice_repo import overdue_invoices
import smtplib

def run():
    for invoice_id, email in overdue_invoices():
        send_reminder(email, invoice_id)

def send_reminder(email, invoice_id):
    s = smtplib.SMTP("localhost")
    s.sendmail("billing@shop.example", [email], f"Invoice {invoice_id} is overdue")
