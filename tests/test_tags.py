"""Tests for the greeking template tags."""

import pytest
from django.template import Context, Template, TemplateSyntaxError

from greeking import latimes_ipsum, quotables
from greeking.jabberwocky import get_grafs, get_html
from greeking.pangrams import PANGRAMS


def render(template: str, **context: object) -> tuple[Context, str]:
    """Render a template string.

    Args:
        template: The template source.
        **context: Variables to put in the template context.

    Returns:
        The context and the rendered output.
    """
    ctx = Context(context)
    return ctx, Template(template).render(ctx)


@pytest.mark.unit
def test_jabberwocky() -> None:
    """Test the tag for pulling jabberwocky."""
    for graphs in range(1, 8):
        _, out = render("{% load greeking_tags %}{% jabberwocky " + str(graphs) + " %}")
        assert out == get_html(get_grafs(graphs))
    render("{% load greeking_tags %}{% jabberwocky foobar %}")
    render("{% load greeking_tags %}{% jabberwocky %}")
    with pytest.raises(TemplateSyntaxError):
        render("{% load greeking_tags %}{% jabberwocky foo bar %}")


@pytest.mark.unit
def test_pangrams() -> None:
    """Test the tag for pulling pangrams."""
    for language in PANGRAMS:
        render("{% load greeking_tags %}{% pangram '" + language + "' %}")
    with pytest.raises(TemplateSyntaxError):
        render("{% load greeking_tags %}{% pangram foobar %}")
    with pytest.raises(TemplateSyntaxError):
        render("{% load greeking_tags %}{% pangram en foobar %}")
    render("{% load greeking_tags %}{% pangram %}")


@pytest.mark.unit
def test_greek_comments() -> None:
    """Test the tag for pulling greek comments."""
    ctx, _ = render("{% load greeking_tags %}{% greek_comment_list as comment_list %}")
    for comment in list(ctx["comment_list"]):
        comment_dict = {
            "user_name": comment.user_name,
            "user_email": comment.user_email,
            "user_url": comment.user_url,
            "comment": comment.comment,
            "submit_date": comment.submit_date,
        }
        match = quotables.HIPHOP[comment.comment_id]
        for key, value in comment_dict.items():
            assert value == match[key]


@pytest.mark.unit
def test_place_kittens() -> None:
    """Test the tag for pulling placekitten images."""
    _, out = render("{% load greeking_tags %}{% placekitten 200 200 %}")
    assert out == '<img src="http://placekitten.com/200/200/"/>'
    with pytest.raises(TemplateSyntaxError):
        render("{% load greeking_tags %}{% placekitten foobar %}")


@pytest.mark.unit
def test_latimes_ipsum() -> None:
    """Test the Los Angeles Times filler objects and their tags."""
    story = latimes_ipsum.get_story()
    assert isinstance(story, latimes_ipsum.Story)
    assert isinstance(story.content, str)

    assert isinstance(latimes_ipsum.get_quote(), latimes_ipsum.Quote)

    render("{% load greeking_tags %}{% latimes_story as obj %}")
    render(
        "{% load greeking_tags %}{% latimes_quote as obj %} {{ obj.quote }} {{ obj.source }}"
    )
