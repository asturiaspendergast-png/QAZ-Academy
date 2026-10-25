class EnvironmentInterpreter:
    def combine(self, temperature=None, pressure=None, humidity=None, air=None):
        return {
            "temperature": temperature,
            "pressure": pressure,
            "humidity": humidity,
            "air_quality": air,
        }
