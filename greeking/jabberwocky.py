"""Pull text from Lewis Carroll's poem Jabberwocky for template greeking."""

from django.utils.html import format_html
from django.utils.safestring import mark_safe

VERSE = """'Twas brillig, and the slithy toves
Did gyre and gimble in the wabe;
All mimsy were the borogoves,
And the mome raths outgrabe.

"Beware the Jabberwock, my son!
The jaws that bite, the claws that catch!
Beware the Jubjub bird, and shun
The frumious Bandersnatch!"

He took his vorpal sword in hand:
Long time the manxome foe he sought-
So rested he by the Tumtum tree,
And stood awhile in thought.

And as in uffish thought he stood,
The Jabberwock, with eyes of flame,
Came whiffling through the tulgey wood,
And burbled as it came!

One, two! One, two! and through and through
The vorpal blade went snicker-snack!
He left it dead, and with its head
He went galumphing back.

"And hast thou slain the Jabberwock?
Come to my arms, my beamish boy!
O frabjous day! Callooh! Callay!"
He chortled in his joy.

'Twas brillig, and the slithy toves
Did gyre and gimble in the wabe;
All mimsy were the borogoves,
And the mome raths outgrabe."""


def get_grafs(count: int = 7) -> list[str]:
    """Return the specified number of paragraphs from Jabberwocky.

    The default is seven, which will return the entire poem.

    Args:
        count: The number of paragraphs to return.

    Returns:
        The paragraphs.

    Examples:
        >>> len(get_grafs(2))
        2
    """
    return list(VERSE.split("\n\n")[0:count])


def get_html(grafs: list[str]) -> str:
    """Render the grafs provided in HTML by wrapping them in <p> tags.

    Linebreaks are replaced with <br> tags.

    Args:
        grafs: The paragraphs to render.

    Returns:
        The HTML, marked safe for Django templates.

    Examples:
        >>> get_html(["One"])
        '<p>One</p>'
    """
    html = [format_html("<p>{}</p>", p) for p in grafs]
    html = [p.replace("\n", "<br>") for p in html]
    return mark_safe("\n\n".join(html))
