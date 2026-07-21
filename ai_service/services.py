from .providers import get_provider


def chat_with_ai(message, level):
    """
    AI bilan suhbat qiladi va natijani qaytaradi.
    """

    provider = get_provider()

    result = provider.chat(
        message=message,
        level=level,
    )

    return result