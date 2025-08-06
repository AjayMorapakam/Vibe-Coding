from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import sys
import io
import json

def home(request):
    return render(request, 'home.html')

def programming(request):
    languages = [
        'Python', 'Java', 'JavaScript', 'C++', 'C#', 'C', 'SQL', 'PHP', 'Ruby', 'Go', 'R'
    ]
    selected = request.GET.get('lang')
    if selected == 'Python':
        return redirect('python_topics')
    return render(request, 'programming.html', {'languages': languages, 'selected': selected})

def testing(request):
    tools = [
        'Selenium', 'Testsigma', 'LambdaTest', 'Apache JMeter', 'TestComplete', 'Cypress', 'Tosca', 'Playwright'
    ]
    selected = request.GET.get('tool')
    return render(request, 'testing.html', {'tools': tools, 'selected': selected})

def python_topics(request):
    return render(request, 'python_topics.html')

def python_exam(request):
    score = None
    codes = list(range(11, 21))
    techs = list(range(21, 31))
    if request.method == 'POST':
        # MCQ answers (first 10)
        answers = {
            'q1': '8',
            'q2': 'var_2',
            'q3': 'float',
            'q4': 'Does nothing',
            'q5': 'except',
            'q6': '3',
            'q7': 'list',
            'q8': 'ab',
            'q9': 'print',
            "q10": "<class 'int'>",
        }
        score = 0
        for q, ans in answers.items():
            if request.POST.get(q) == ans:
                score += 1
        # Auto-score coding questions (factorial and palindrome)
        code1 = request.POST.get('code1', '')
        code2 = request.POST.get('code2', '')
        try:
            local_env = {}
            exec(code1 + '\nresult = factorial(5)', {}, local_env)
            if local_env.get('result') == 120:
                score += 1
        except Exception:
            pass
        try:
            local_env = {}
            exec(code2 + "\nresult = is_palindrome('madam')", {}, local_env)
            if local_env.get('result') in [True, 'True', 'true']:
                score += 1
        except Exception:
            pass
        # The rest (11-30) are required but not auto-scored
        return render(request, 'python_exam.html', {'score': score, 'codes': codes, 'techs': techs})
    return render(request, 'python_exam.html', {'codes': codes, 'techs': techs})

@csrf_exempt
def run_python_code(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        code = data.get('code', '')
        # Prepare a safe environment
        safe_globals = {'__builtins__': {k: __builtins__.__dict__[k] for k in ['range', 'len', 'print', 'int', 'float', 'str', 'list', 'dict', 'set', 'tuple', 'enumerate', 'abs', 'min', 'max', 'sum']}}
        safe_locals = {}
        # Redirect stdout to capture print statements
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()
        try:
            # Execute the code
            exec(code, safe_globals, safe_locals)
            # Get the output
            output = sys.stdout.getvalue()
            return JsonResponse({'output': output, 'error': ''})
        except Exception as e:
            return JsonResponse({'output': '', 'error': str(e)})
        finally:
            # Restore stdout
            sys.stdout = old_stdout
    return JsonResponse({'output': '', 'error': 'Invalid request'}, status=400)
