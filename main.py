# working with strings
from pyscript import display, document

def student_profile(e):
    document.getElementById('output').innerHTML = " "

    name = document.getElementById('name').value
    age = document.getElementById('age').value
    school = document.getElementById('school').value

    message = f'''Student profile
    Name   : {name}
    Age    : {age}
    School : {school}
    
    Notes :
    {name} is currently {age} years old and studies at {school}.
    This information was gathered through input fields and displayed using
    a multiline string in Python via PyScript
    '''

    display(message, target='output')