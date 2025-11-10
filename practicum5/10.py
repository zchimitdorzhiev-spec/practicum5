password = input()
if len(password) != 4:
    print('ERROR')
else:
    if password[0] != password[1] and password[0] != password[2] and password[0] != password[3] and password[1] != password[2] and password[1] != password[3] and password[2] != password[3]:
        if int(password) < 1900 or int(password) > 2050:
            print('OK')
        else:
            print('ERROR')
    else:
        print('ERROR')