class PowerPolicy:
    def mode(self, battery):
        return "low_power" if battery is not None and battery < 0.15 else "normal"
