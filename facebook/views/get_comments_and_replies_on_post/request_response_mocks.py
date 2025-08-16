


RESPONSE_200_JSON = """
[
    {
        "post_id": 1,
        "commenter": {
            "user_id": 1,
            "name": "string",
            "profile_pic": "string"
        },
        "commented_at": "2099-12-31 00:00:00",
        "comment_content": "string",
        "replies_count": 1,
        "replies": [
            {
                "comment_id": 1,
                "commenter": {
                    "id": 1,
                    "name": "string",
                    "profile_pic": "string"
                },
                "commented_at": "2099-12-31 00:00:00",
                "comment_content": "string",
                "replies_count": 1,
                "replies": [
                    "string"
                ]
            }
        ]
    }
]
"""

RESPONSE_400_JSON = """
{
    "error": "string"
}
"""

RESPONSE_500_JSON = """
{
    "error": "string"
}
"""

