from django.contrib.auth.decorators import login_required
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.shortcuts import render, get_object_or_404

from .models import Contact

CONTACTS_PER_PAGE = 15


@login_required
def contact_list_view(request):
    contact_list = Contact.objects.filter(author=request.user)
    paginator = Paginator(contact_list, CONTACTS_PER_PAGE)
    page_number = request.GET.get('page', 1)

    try:
        contacts = paginator.page(page_number)
    except PageNotAnInteger:
        contacts = paginator.page(1)
    except EmptyPage:
        contacts = paginator.page(paginator.num_pages)

    contacts_showing = len(contacts)
    return render(
        request, 'contacts/list.html',
        {
            'contacts': contacts,
            'paginator': paginator,
            'contacts_showing': contacts_showing,
        }
    )


@login_required
def contact_detail_view(request, contact_id):
    contact = get_object_or_404(
        Contact,
        id=contact_id,
        author=request.user
    )
    return render(
        request, 'contacts/detail.html',
        {'contact': contact}
    )
