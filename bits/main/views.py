
from django.shortcuts import render, redirect
from .models import Student


def admission(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        mobile = request.POST.get('mobile')
        course = request.POST.get('course')
        total_fees = int(request.POST.get('total_fees', 0))
        paid_fees = int(request.POST.get('paid_fees', 0))

        if paid_fees > total_fees:
            return render(request, 'admission.html', {
                'error': 'Paid fees cannot be greater than total fees.'
            })

        Student.objects.create(
            name=name,
            mobile=mobile,
            course=course,
            total_fees=total_fees,
            paid_fees=paid_fees
        )

        return redirect('filter')

    return render(request, 'admission.html')


def enquiry(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST.get('name'),
            mobile=request.POST.get('mobile', ''),
            course=request.POST.get('course', ''),
            total_fees=0,
            paid_fees=0
        )

        return redirect('filter')

    return render(request, 'enquiry.html')


def fee_filter(request):
    data = Student.objects.all().order_by('-date')

    month = request.GET.get('month')
    year = request.GET.get('year')
    course = request.GET.get('course')

    if month:
        try:
            month = int(month)
            if 1 <= month <= 12:
                data = data.filter(date__month=month)
        except ValueError:
            pass

    if year:
        try:
            year = int(year)
            if 1900 <= year <= 2100:
                data = data.filter(date__year=year)
        except ValueError:
            pass

    if course:
        data = data.filter(course=course)

    # Remaining fees calculation
    for student in data:
        student.remaining_fees = max(
            student.total_fees - student.paid_fees, 0
        )

        if student.total_fees == 0:
            student.fee_status = 'Enquiry'
        elif student.paid_fees >= student.total_fees:
            student.fee_status = 'Full Paid'
        elif student.paid_fees == 0:
            student.fee_status = 'Pending'
        else:
            student.fee_status = 'Half Paid'

    return render(request, 'filter.html', {
        'data': data
    })
