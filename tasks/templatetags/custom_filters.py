# tasks/templatetags/custom_filters.py
from django import template
import re

register = template.Library()

@register.filter
def clean_force_error(value):
    """
    Simplifies unique constraint errors like:
    "Force member with this No already exists." 
    to "already exists."
    """
    # Convert to string in case it's a list
    value = str(value)

    # Check if it's a 'already exists' message and simplify it
    if "already exists" in value:
        return "already exists."

    # Otherwise, clean brackets/quotes
    value = re.sub(r"[\[\]']+", "", value)
    return value.strip()
