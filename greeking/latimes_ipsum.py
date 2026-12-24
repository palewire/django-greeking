"""Create objects from past Los Angeles Times stories for use as boilerplate."""

from datetime import datetime

from django.utils import lorem_ipsum

#
# Objects
#


class Story:
    """A boilerplate story."""

    def __init__(
        self,
        slug: str,
        headline: str,
        byline: str,
        pub_date: datetime,
        canonical_url: str,
        kicker: str,
        description: str,
        sources: str,
        credits: str,
        content: str,
    ) -> None:
        """Create a story.

        Args:
            slug: The URL slug.
            headline: The headline.
            byline: The byline.
            pub_date: The publication date.
            canonical_url: The canonical URL.
            kicker: The kicker.
            description: The description.
            sources: The sources.
            credits: The credits.
            content: The body text.
        """
        self.slug = slug
        self.headline = headline
        self.byline = byline
        self.pub_date = pub_date
        self.canonical_url = canonical_url
        self.kicker = kicker
        self.description = description
        self.sources = sources
        self.credits = credits
        self.content = content


class Quote:
    """A quote."""

    def __init__(self, quote: str, source: str) -> None:
        """Create a quote.

        Args:
            quote: The quote text.
            source: Who said it.
        """
        self.quote = quote
        self.source = source


#
# Retrieval methods
#


def get_story() -> Story:
    """Return a boilerplate story as an object.

    Returns:
        The story.

    Examples:
        >>> get_story().headline
        'This is not a headline'
    """
    return Story(
        slug="la-data-latimes-ipsum",
        headline="This is not a headline",
        byline="This is not a byline",
        pub_date=datetime.now(),
        canonical_url="http://www.example.com/",
        kicker="This is not a kicker",
        description=lorem_ipsum.COMMON_P.split(".")[0],
        sources="This is not a source",
        credits="This is not a credit",
        content=str("\n\n".join(lorem_ipsum.paragraphs(6))),
    )


def get_quote() -> Quote:
    """Return a quote and its source.

    Returns:
        The quote.

    Examples:
        >>> get_quote().quote
        'This is not a pull quote'
    """
    return Quote(quote="This is not a pull quote", source="This is not a quote source")
