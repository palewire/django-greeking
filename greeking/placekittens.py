"""Utility for generating placeholder kitten images."""

URL = "http://placekitten.com/%(width)s/%(height)s/"


def get_url(width: int | str, height: int | str, color: bool = True) -> str:
    """Craft the URL for a placekitten image.

    By default they are in color. To retrieve a grayscale image, set
    the color kwarg to False. The color argument is accepted for backwards
    compatibility and does not change the URL.

    Args:
        width: The width of the image in pixels.
        height: The height of the image in pixels.
        color: Whether the image should be in color. Ignored.

    Returns:
        The image URL.

    Examples:
        >>> get_url(250, 400)
        'http://placekitten.com/250/400/'
    """
    return URL % {"width": width, "height": height}
