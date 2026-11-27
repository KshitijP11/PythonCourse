contacts={
    'number' : '4',
    'students':
    [
        {'name':'Kshitij Pande', 'Phone':'9900369037'},
         {'name':'Akanksha Pande', 'Phone':'8861629906'},
         {'name':'Aishani Pande','Phone':'+1 88800228391'},
         {'name':'Mishka Pande','Phone':'+1 647973897393'}
    ]
}

for student in contacts['students']:
 print(student['Phone'])
 if student['name'] == 'Mishka Pande':
    student['Phone'] = '+61 7328663728'

student_detail = contacts['students']
print(student_detail)


