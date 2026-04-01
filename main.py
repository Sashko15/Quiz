quest={'cuantos planetas hay?':'8',
       'stolicha franchii':'Paris'
       }

score = 0
for q,a in quest.items():
    user_answer = input(q + ' ')
    if user_answer.lower() == a.lower():
        score += 1
        print('Correcto')
    else:
        print('Incorrecto')
print(f'tu respuesta es {score}')

