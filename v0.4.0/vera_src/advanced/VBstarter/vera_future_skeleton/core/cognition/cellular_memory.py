from dataclasses import dataclass

@dataclass
class CognitiveCell:
    activation: float = 0.0
    salience: float = 0.0
    confidence: float = 0.0
    decay: float = 0.05
    label: str | None = None

class CognitiveCellField:
    """
    A generalized cellular field inspired by local-interaction systems.
    It is NOT Conway's Game of Life. Cells carry semantic/continuous state.
    """
    def __init__(self, width=24, height=24):
        self.width = width
        self.height = height
        self.cells = [[CognitiveCell() for _ in range(width)] for _ in range(height)]

    def step(self):
        next_grid = [[CognitiveCell() for _ in range(self.width)] for _ in range(self.height)]
        for y in range(self.height):
            for x in range(self.width):
                cell = self.cells[y][x]
                neighbors = list(self._neighbors(x, y))
                neighbor_activation = sum(n.activation for n in neighbors) / max(1, len(neighbors))
                state = max(0.0, cell.activation * (1.0 - cell.decay) + neighbor_activation * 0.10)
                next_grid[y][x] = CognitiveCell(
                    activation=state,
                    salience=cell.salience,
                    confidence=cell.confidence,
                    decay=cell.decay,
                    label=cell.label,
                )
        self.cells = next_grid

    def _neighbors(self, x, y):
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if not dx and not dy:
                    continue
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.width and 0 <= ny < self.height:
                    yield self.cells[ny][nx]
