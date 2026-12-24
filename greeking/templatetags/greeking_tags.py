"""Template tags that print filler text, images and comments."""

from django import template
from django.utils.html import format_html

from greeking import quotables
from greeking.jabberwocky import get_grafs
from greeking.jabberwocky import get_html as get_jabberwocky_html
from greeking.latimes_ipsum import Quote, Story, get_quote, get_story
from greeking.pangrams import get_html as get_pangram_html
from greeking.pangrams import get_pangram
from greeking.placekittens import get_url as get_placekitten_url
from greeking.quotables import Quotable

register = template.Library()


@register.simple_tag
def latimes_story() -> Story:
    """Return a latimes_ipsum Story object.

    It has many possible variables, including slug, headline, byline, pub_date,
    canonical_url, kicker, description, sources, credits, and image (which are
    used for header images and has a default size of 900).

    Returns:
        The story.

    Example:
        {% latimes_story as obj %}
            {{ obj.headline }}
            {{ obj.byline }}
            {{ obj.caption }}

    """
    return get_story()


@register.simple_tag
def latimes_quote() -> Quote:
    """Return an latimes_ipsum Quote object.

    Returns:
        The quote.

    Example:
        {% latimes_quote as obj %}
            {{ obj.quote }}
            {{ obj.source }}

    """
    return get_quote()


@register.simple_tag
def placekitten(width: int | str, height: int | str) -> str:
    """Create an image of a random kitten at the provided width and height.

    Args:
        width: The width of the image in pixels.
        height: The height of the image in pixels.

    Returns:
        An HTML image tag.

    Usage format:

        {% placekitten [width] [height] %}

    Example usage:

        Color image at 250 wide and 400 high
        {% placekitten 250 400 %}
    """
    url = get_placekitten_url(width, height)
    return format_html('<img src="{}"/>', url)


@register.simple_tag
def greek_comment_list() -> list[Quotable]:
    """Allow a template-level call of filler comments.

    Returns:
        The comments.

    Example usage:
    {% greek_comment_list as comment_list %}
    {% for comment in comment_list %}
        <div id="c{{ comment.id }}">
                <p>{{ comment.comment }}</p>
                <p>{{ comment.user_name }}</p>
                <p>{{ comment.submit_date|date:"F j, Y" }}</p>
                <p><a href="mailto:{{ comment.user_email }}">
                    {{ comment.user_email }}
                 </a></p>
                <p><a href="{{ comment.user_url }}">
                    {{ comment.user_url }}
                </a></p>
        </div>
    {% endfor %}
    """
    return quotables.get_comment_list()


@register.simple_tag
def pangram(language: str = "en") -> str:
    """Print a pangram in the specified language.

    A pangram is a phrase that includes every letter of an alphabet.

    Default is English. For a full list of available languages,
        refer to pangrams.py

    Args:
        language: The two-letter abbreviation of the language.

    Returns:
        The pangram as HTML.

    Raises:
        TemplateSyntaxError: If there is no pangram for the language.

    Usage format::

        {% pangram [language] %}

    ``language`` is the two-letter abbreviation the desired language.

    Examples:
        * ``{% pangram %}`` will output the default English pangram.
        * ``{% pangram 'fr' %}`` will output a French pangram.
    """
    try:
        pangram = get_pangram(language)
    except KeyError:
        raise template.TemplateSyntaxError(
            f"Could not find a pangram for {language!r} abbreviation"
        ) from None
    return get_pangram_html(pangram)


@register.simple_tag
def jabberwocky(count: int = 7) -> str:
    """Print paragraphs from Lewis Caroll's poem Jabberwocky for greeking in templates.

    Usage format::

        {% jabberwocky [count] %}

    ``count`` is a number (or variable) containing the number of paragraphs or
    words to generate (default is 7, which prints the entire poem).

    Args:
        count: The number of paragraphs to print.

    Returns:
        The paragraphs as HTML.

    Examples:
        * ``{% jabberwocky %}`` will output the common "lorem ipsum" paragraph
        * ``{% jabberwocky 3 %}`` will output three paragraphs from the poem
    """
    return get_jabberwocky_html(get_grafs(count or 7))
