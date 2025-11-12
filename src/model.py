# src/model.py
import numpy as np

class FirstOrderThermal:
    def __init__(self, tau=3600.0, beta=0.05):
        """
        tau: konstanta waktu (detik)
        beta: gain dari sinyal kontrol u(t) (°C per unit u)
        """
        self.tau = float(tau)
        self.beta = float(beta)

    def dTdt(self, T, Tamb, u):
        return (Tamb - T) / self.tau + self.beta * u

    def step_rk4(self, T, Tamb, u, dt):
        # if dt == 0 -> return same
        if dt <= 0:
            return T
        k1 = self.dTdt(T, Tamb, u)
        k2 = self.dTdt(T + 0.5*dt*k1, Tamb, u)
        k3 = self.dTdt(T + 0.5*dt*k2, Tamb, u)
        k4 = self.dTdt(T + dt*k3, Tamb, u)
        return T + (dt/6.0)*(k1 + 2*k2 + 2*k3 + k4)
