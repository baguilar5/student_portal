from django.shortcuts import render

def student_form(request):
    if request.method == 'POST':
        # 1. Collect submitted values
        student_name = request.POST.get('student_name', '').strip()
        student_id = request.POST.get('student_id', '').strip()
        major = request.POST.get('major', '')
        class_standing = request.POST.get('class_standing', '')
        languages_list = request.POST.getlist('languages')
        grad_year = request.POST.get('grad_year', '')
        comments = request.POST.get('comments', '').strip()

        # 2. Validate required fields
        if not student_name or not student_id:
            error_message = "Error: Student Name and Student ID cannot be blank."
            return render(request, 'registration/form.html', {'error': error_message})

        # 3. Format checkboxes and optional comments for clean display
        languages = ", ".join(languages_list) if languages_list else "None selected"
        if not comments:
            comments = "No comments provided"

        # 4. Pass collected values to the results template
        context = {
            'student_name': student_name,
            'student_id': student_id,
            'major': major,
            'class_standing': class_standing,
            'languages': languages,
            'grad_year': grad_year,
            'comments': comments,
        }
        return render(request, 'registration/results.html', context)

    # If GET request, simply render the blank form
    return render(request, 'registration/form.html')
