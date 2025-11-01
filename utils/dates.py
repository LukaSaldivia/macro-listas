from datetime import datetime, timedelta
def generar_fecha_actual(formato="%Y-%m-%d"):
    """Genera la fecha actual en formato YYYY-MM-DD."""
    return datetime.now().strftime(formato)

def generar_fecha_anterior(dias):
    """Genera la fecha de hace 'dias' días en formato YYYY-MM-DD."""
    fecha_anterior = datetime.now() - timedelta(days=dias)
    return fecha_anterior.strftime("%Y-%m-%d")

def esta_dentro_de_fecha(fecha_ancla, fecha_verificar, dias):
    """
    Verifica si 'fecha_verificar' está dentro de 'dias' días antes de 'fecha_ancla'.

    Ambas fechas deben estar en formato YYYY-MM-DD.
    """
    formato_fecha = "%Y-%m-%d"
    fecha_ancla_dt = datetime.strptime(fecha_ancla, formato_fecha)
    fecha_verificar_dt = datetime.strptime(fecha_verificar, formato_fecha)
    
    diferencia = fecha_ancla_dt - fecha_verificar_dt
    return 0 <= diferencia.days <= dias


# Testing the functions
if __name__ == "__main__":
    print("Fecha actual:", generar_fecha_actual())
    dias = 7
    print(f"Fecha hace {dias} días:", generar_fecha_anterior(dias))
    
    fecha_ancla = generar_fecha_actual()
    fecha_verificar = generar_fecha_anterior(90)
    print(f"¿La fecha {fecha_verificar} está dentro de {dias} días antes de {fecha_ancla}?:",
          esta_dentro_de_fecha(fecha_ancla, fecha_verificar, dias))