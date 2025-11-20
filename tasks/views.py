from django.shortcuts import render, redirect
from django.contrib import messages
from tasks.models import Company
from tasks.forms import ForceModelForm, PresentModelForm, PermanentModelForm

# ---------------------------------------------------
# Dashboard
# ---------------------------------------------------
def Dashboard(request):
   
    return render(request, 'dashboard/dashboard.html')

# ---------------------------------------------------
# Bn HQ
# ---------------------------------------------------
def List_of_All_Branch(request):
   
    return render(request, 'bnhq/list.html')
# ---------------------------------------------------
# Force Bio Data Entry 
# ---------------------------------------------------
def Force_bio(request):
    if request.method == 'POST':
        force_form = ForceModelForm(request.POST)
        present_form = PresentModelForm(request.POST)
        permanent_form = PermanentModelForm(request.POST)

        # Form validation
        if force_form.is_valid() and present_form.is_valid() and permanent_form.is_valid():
            # Save ForceMember
            force = force_form.save()
            force.company.add(Company.objects.get(id=1))

            # Save PresentAddress
            present = present_form.save(commit=False)
            present.member = force
            present.save()

            # Save PermanentAddress
            permanent = permanent_form.save(commit=False)
            permanent.member = force
            permanent.save()

            # Success message
            messages.success(request, "saved successfully!")
            return redirect('force-bio')

        else:
            # Debug: print form errors to console
            messages.error(request, "Please fix the errors!")
            print("errors:", force_form.errors)
            print("errors:", present_form.errors)
            print("errors:", permanent_form.errors)

    else:
        force_form = ForceModelForm()
        present_form = PresentModelForm()
        permanent_form = PermanentModelForm()

    context = {
        'force_form': force_form,
        'present_form': present_form,
        'permanent_form': permanent_form,
    }
    return render(request, 'dashboard/bio.html', context)

