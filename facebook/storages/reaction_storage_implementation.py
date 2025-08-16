from django.db.models import Count

from facebook.interactors.dtos.post_details_dto import ReactionDTO
from facebook.interactors.storage_interfaces.reaction_storage_interface import ReactionStorageInterface
from facebook.models.ReactionModel import Reactions

class ReactionStorageImplementation(ReactionStorageInterface):
    def fetch_post_reactions(self, post_id: int) -> ReactionDTO:
        reactions_qs = (
            Reactions.objects
            .filter(post_id=post_id, comment__isnull=True)
            .values('reaction')
            .distinct()
        )
        reaction_types = [reaction['reaction'] for reaction in reactions_qs]
        reaction_count = sum(Reactions.objects.filter(post_id=post_id, reaction=r).count() for r in reaction_types)
        return ReactionDTO(
            count=reaction_count,
            types=reaction_types,
        )

    def fetch_comment_reactions(self,comment_id:int) ->ReactionDTO:
        reactions_qs = (
            Reactions.objects
            .filter(comment_id=comment_id)
            .values('reaction')
            .annotate(count=Count('reaction'))
            .order_by('reaction')
        )
        reaction_types = [reaction['reaction'] for reaction in reactions_qs]
        reaction_count = sum(reaction['count'] for reaction in reactions_qs)

        return ReactionDTO(
            count=reaction_count,
            types=reaction_types
        )
