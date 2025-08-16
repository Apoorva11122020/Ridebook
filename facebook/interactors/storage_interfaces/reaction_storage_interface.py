from facebook.interactors.dtos.post_details_dto import ReactionDTO

class ReactionStorageInterface:
    def fetch_post_reactions(self,post_id:int)->ReactionDTO:
        pass

    def fetch_comment_reactions(self,comment_id:int)->ReactionDTO:
        pass