from django.shortcuts import render

# def age_calculator(request):
#     age_result = None  
#     if request.method == "POST":
#         days = request.POST.get("days")

#         if days:
#             days = int(days)
#             if days > 0:
#                 years = days // 365
#                 remaining_days = days % 365
#                 months = remaining_days // 30
#                 final_days = remaining_days % 30
#                 hours = days * 24
#                 minutes = hours * 60

#                 age_result = {
#                     "years": years,
#                     "months": months,
#                     "days": final_days,
#                     "hours": "{:,}".format(hours),
#                     "minutes": "{:,}".format(minutes),
#                 }
# Age Calculator
def age_calculator(request):
    context = {
        "months": "",
        "weeks": "",
        "days": "",
        "hours": "",
        "minutes": "",
        "seconds": ""
    }

    if request.method == "POST":
        
            age_input = request.POST.get("txtAge")
            if age_input and age_input.isdigit():
                age = int(age_input)
                
                context["months"] = age * 12
                context["weeks"] = age * 52
                context["days"] = age * 365
                context["hours"] = age * 8760
                context["minutes"] = age * 525600
                context["seconds"] = age * 31536000
            

    return render(request, 'age.html', context)