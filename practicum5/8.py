N = int(input())
skili = N // 29
galeon = N // 29 // 17
if galeon > 0: #galeon
    print(f'{galeon} галеонов')
if skili - galeon * 17 > 0: #skili
    print(f'{skili - galeon * 17} скилей')
if N - (skili - galeon * 17) * 29 - galeon * 17 * 29 > 0:
    print(f'{N - (skili - galeon * 17) * 29 - galeon * 17 * 29} кнатов')