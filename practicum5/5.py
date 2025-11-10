height = int(input())
weight = int(input())
IMT = weight/((height * 0.01) ** 2)

if IMT < 16:
    print('выраженный дефицит массы тела')
if IMT >= 16 and IMT < 18.5:
    print('недостаточная масса тела')
if IMT >= 18.5 and IMT < 25:
    print('норма')
if IMT >= 25 and IMT < 30:
    print('избыточная масса тела')
if IMT >= 30 and IMT < 35:
    print('ожирение первой степени')
if IMT >= 35 and IMT < 40:
    print('ожирение второй степени')
if IMT >= 40:
    print('ожирение третьей степени')