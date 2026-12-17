from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import GymMemberForm
from .models import GymMember


class MemberListView(ListView):
    model = GymMember
    context_object_name = "members"
    template_name = "members/member_list.html"
    queryset = GymMember.objects.order_by("name")


class MemberCreateView(CreateView):
    model = GymMember
    form_class = GymMemberForm
    template_name = "members/member_form.html"
    success_url = reverse_lazy("member_list")


class MemberUpdateView(UpdateView):
    model = GymMember
    form_class = GymMemberForm
    template_name = "members/member_form.html"
    context_object_name = "members"
    success_url = reverse_lazy("member_list")


class MemberDeleteView(DeleteView):
    model = GymMember
    template_name = "members/member_confirm_delete.html"
    context_object_name = "members"
    success_url = reverse_lazy("member_list")
