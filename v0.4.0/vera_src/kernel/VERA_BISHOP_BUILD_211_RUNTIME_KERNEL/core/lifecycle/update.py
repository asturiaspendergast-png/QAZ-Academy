class UpdateManager:
    def stage(self, version, artifact):
        return {"version": version, "artifact": artifact, "status": "staged"}
