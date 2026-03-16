from django import forms
class SmsForm(forms.Form):
    subject = forms.CharField()
    mail_to = forms.EmailField()