class TarjetaCredito:
    
    #Incluye en este método valores por default
    def __init__(self, saldo_pagar, limite_credito, porintereses):
        self.saldo_pagar = saldo_pagar
        self.limite_credito = limite_credito
        self.porintereses = porintereses
        self.intereses = 0

        
        #TU CODIGO (Aquí va los atributos de instancia y sus asignaciones de valor)
    def compra(self, monto):
        self.saldo_pagar+=monto
        if self.saldo_pagar<=self.limite_credito:
            self.intereses+=monto*self.porintereses
        else:
            self.saldo_pagar-=monto
            print("Tarjeta Rechazada, has alcanzado tu límite de crédito")
        return self
    def pago(self, monto):
        self.saldo_pagar-=monto
        return self
    def mostrar_info_tarjeta(self):
        print(f"Saldo a pagar ${self.saldo_pagar} + ${self.intereses} de interes")
        return self
    def cobrar_interes(self):
        self.saldo_pagar+=self.intereses
        self.intereses=0
        return self


#tarje1=TarjetaCredito(0,10000,0.03)
#tarje2=TarjetaCredito(5000,15000,0.02)
#tarje3=TarjetaCredito(2000,12000,0.05)

#tarje1.compra(2000).compra(5000).pago(6000).cobrar_interes().mostrar_info_tarjeta()
#tarje2.compra(3000).compra(3000).compra(4000).pago(10000).pago(5000).cobrar_interes().mostrar_info_tarjeta()
#tarje3.compra(1000).compra(1000).compra(1000).compra(7000).compra(2000).mostrar_info_tarjeta()


