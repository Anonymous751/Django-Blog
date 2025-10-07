
from django import template

register = template.Library()

@register.filter
def tag_color(tag_name):
    """Return Tailwind CSS classes based on tag name."""
    colors = {
        "Work": "bg-red-200 dark:bg-red-600 text-red-800 dark:text-red-100",
        "Personal": "bg-green-200 dark:bg-green-600 text-green-800 dark:text-green-100",
        "Urgent": "bg-yellow-200 dark:bg-yellow-600 text-yellow-800 dark:text-yellow-100",
        "Important": "bg-purple-200 dark:bg-purple-600 text-purple-800 dark:text-purple-100",
        # fallback
        "default": "bg-blue-200 dark:bg-blue-600 text-blue-800 dark:text-blue-100",
    }
    return colors.get(tag_name, colors["default"])
