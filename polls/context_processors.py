from .models import Show, NominationChoice, VotingConfig


def show_table_status(request):
    return {"has_shows": Show.objects.exists()}


def nomination_choice_table_status(request):
    return {"has_nominations": NominationChoice.objects.exists()}

def voting_phase_status(request):
    return {"final_voting_phase": VotingConfig.objects.get(pk=1).finals_enabled}
