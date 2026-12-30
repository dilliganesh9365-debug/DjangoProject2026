from django.shortcuts import render, redirect, get_object_or_404
from .models import Contacts
from .forms import ContactsForm

def contact_list(request):
    form = ContactsForm()

    if request.method == 'POST':
        form = ContactsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contacts_list')
    contacts = Contacts.objects.all()
    return render(request, 'contacts/contact.html', {'form': form, 'contacts': contacts})

def contact_update(request, id):
    contact = get_object_or_404(Contacts, id=id)
    if request.method == 'POST':
        form = ContactsForm(request.POST,instance=contact)
        if form.is_valid():
            form.save()
            return redirect('contacts_list')
    else:
        form = ContactsForm(instance=contact)
        return render(request, 'contacts/edit.html', {'form': form})

def contact_delete(request, id):
    contact = get_object_or_404(Contacts, id=id)
    if request.method == 'POST':
        contact.delete()
        return redirect('contacts_list')
    return render(request, 'contacts/delete.html', {'contact': contact})
