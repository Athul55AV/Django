from django.test import TestCase

# Create your tests here.
# <a href="{% url 'update' user.id %}">update</a>
#                 <form action="{% url 'delete' user.id %}" method="POST">
#                     {% csrf_token %}
#                     <input type="submit" value="delete"/>
#                 </form>