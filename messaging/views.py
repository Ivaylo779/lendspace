from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect, get_object_or_404, render
from django.views import View
from django.views.generic import DetailView, ListView
from listings.models import Listing
from .forms import MessageForm
from .models import Conversation, Message


# Create your views here.
class ConversationView(LoginRequiredMixin, DetailView):
    model = Conversation
    context_object_name = 'conversation'
    template_name = 'messaging/detail.html'

    def get_queryset(self):
        return Conversation.objects.filter(
            participants=self.request.user
        ).select_related('listing').prefetch_related('participants', 'messages__sender')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['form'] = MessageForm()

        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()

        form = MessageForm(request.POST)

        if form.is_valid():
            message = form.save()
            message.conversation = self.object
            message.sender = request.user
            message.save()

            return redirect(
                'messages:conversation',
                pk=self.object.pk,
            )

        return self.render_to_response(
            self.get_context_data(form=form)
        )

class ConversationCreateView(LoginRequiredMixin, View):
    def post(self, request, listing_id):
        listing = get_object_or_404(
            Listing,
            pk=listing_id,
            status=Listing.StatusChoices.PUBLISHED
        )

        if listing.owner == request.user:
            raise PermissionDenied

        conversation = Conversation.objects.filter(
                listing=listing,
                participants=request.user,
        ).filter(participants=listing.owner).first()

        if not conversation:
            conversation = Conversation.objects.create(
                listing=listing,
            )

        conversation.participants.add(request.user, listing.owner)

        content = request.POST.get('content', '').strip()

        if content:
            Message.objects.create(
                conversation=conversation,
                sender=request.user,
                content=content
            )

            conversation.save()

        return redirect(
            'messages:conversation',
            pk=conversation.pk,
        )

class ConversationListView(LoginRequiredMixin, ListView):
    model = Conversation
    context_object_name = 'conversations'
    template_name = 'messaging/list.html'

    def get_queryset(self):
        return Conversation.objects.filter(
            participants=self.request.user
        ).select_related('listing').prefetch_related('participants', 'messages').order_by('-updated_at')