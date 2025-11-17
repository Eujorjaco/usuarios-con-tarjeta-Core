from Tarjetacredito_core_JorgeVargas import TarjetaCredito


class Usuario:

    def __init__(self, nombre, apellido, email, saldo_pagar=0,limite_credito=20000,porintereses=0.015):

        self.nombre = nombre

        self.apellido = apellido

        self.email = email

        self.tarjetas = [TarjetaCredito(saldo_pagar=saldo_pagar,limite_credito=limite_credito,porintereses=porintereses)]  # Agregamos esta línea

        self.tarjeta_actual= self.tarjetas[0]

    def hacer_compra(self,monto):
        self.tarjeta_actual.compra(monto)
        return self
    def hacer_pago(self,monto):
        self.tarjeta_actual.pago(monto)
        return self
    def mostrar_saldo_usuario(self):
        print(f"Usuario: {self.nombre} {self.apellido}, con email: {self.email} tiene un:")
        self.tarjeta_actual.mostrar_info_tarjeta()
        return self


usuario_jorge=Usuario("jorge","varga","j1996vq@gmail.com", saldo_pagar=5000, limite_credito=20000, porintereses=0.02)
usuario_jorge.hacer_compra(10000).hacer_pago(2000).mostrar_saldo_usuario()