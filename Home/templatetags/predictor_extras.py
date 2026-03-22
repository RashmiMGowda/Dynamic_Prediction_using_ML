#from django import template
#register=template.Library()
from django.template.defaulttags import register

@register.filter
def getArray(lable_encoder_dict,f):
    return lable_encoder_dict.get(f)
#register.filter('getArray', getArray)
