def gastos_envio(subtotal):
    if subtotal <= 0:
        raise ValueError("El subtotal debe ser positivo")
    if subtotal >= 50:
        return 0
    return 5
