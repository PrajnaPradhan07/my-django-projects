from django.shortcuts import render
import random
# Create your views here.
def result_view(request):
    msg_list = [
        'golden days are ahead',
        'better to fight now than to regret later',
        'this month you will get a job',
        'chances of marriage this year is minimal'
    ]
    names_list = [
        'Prajna', 'Kajal', 'Lipsa', 'Preeti', 'Jyosna'
    ]

    name = random.choice(names_list)
    msg = random.choice(msg_list)
    my_dict = {'name':name,'msg':msg}
    return render(request,'testapp/astr.html',my_dict)