'''
horas = int(input("Ingrese hora: "))
minutos = int(input("Ingrese minutos: "))
segundos = int(input("Ingrese segundos: "))
dias = int(input("Ingrese dias: "))


segs_minutos = (60 * minutos);
horas_minutos = (horas * 60 * 60)
dias_segundos = (86400 * dias )

print(segs_minutos + horas_minutos + dias_segundos)

'''

segundos = int(input("Ingrese segundos: "))

segundoaminutos = (segundos // 60)
minutosahoras = (segundoaminutos // 60)
horasdias = (minutosahoras // 24)




print(f"Los dias son: {horasdias}, las horas son: {minutosahoras}, los minutos son: {segundoaminutos}")
