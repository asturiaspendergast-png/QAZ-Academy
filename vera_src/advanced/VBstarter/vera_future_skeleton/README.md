# Vera Long-Horizon Cognitive Platform - Starter Scaffold

This repository is an architectural scaffold for evolving the existing Vera v4.7 project.
It intentionally separates perception, cognition, learning, memory, personality, executive
control, embodiment, expression, and infrastructure.

The scaffold is not a complete AGI implementation. Interfaces are deliberately small so
future implementations can replace them without rewriting the rest of the system.

Migration rule: preserve the existing v4.7 public behavior first, then route capabilities
through these interfaces one subsystem at a time.
