# ascii-network-diagram

Welcome to the documentation for **ascii-network-diagram**!
This provides in-depth guidance for using the package, including advanced usage, customization, and integration tips.

---

## Overview

**ascii-network-diagram** is a Python package for generating clear, readable ASCII art network diagrams directly in your terminal or text output. It is ideal for documentation, CLI tools, and environments where graphical diagrams are not practical.

---

## Installation

Install from PyPI:

```sh
pip install ascii-network-diagram
```

---

## Quick Start

Import the main function:

```python
from ascii_network_diagram import star_diagram
```

---

## Function Reference

### star_diagram(nodes, title=None)

Draws a star topology ASCII diagram for 2–12 nodes.

**Parameters:**

- `nodes` (list of dict): Each node is a dictionary with at least:
  - `label` (str): Node label (e.g., "Router, eth0")
  - `vlan` (int or str): VLAN or identifier
  - `connection` (str): Connection label (e.g., "CIR-100")
- `title` (str, optional): Title to display above the diagram.

**Returns:**  
Prints the diagram to stdout.

---

## Usage Examples

### Minimal Example

```python
from ascii_network_diagram import star_diagram

nodes = [
    {"label": "Router, eth0"},
    {"label": "Switch, port1"},
]
star_diagram(nodes)
```

```
┌──────────────────────────────────────────────────────────────────┐
│                                                                  │
│        ┌────────────────┐             ┌────────────────┐         │
│  ────▶ │  Router, eth0  │ ◀═════════▶ │ Switch, port1  │ ◀────   │
│        └────────────────┘             └────────────────┘         │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

### With Title

```python
star_diagram(nodes, title="2 Node Star Diagram")
```

```
┌──────────────────────────────────────────────────────────────────┐
│                                                                  │
│                       2 Node Star Diagram                        │
│                                                                  │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│        ┌────────────────┐             ┌────────────────┐         │
│  ────▶ │  Router, eth0  │ ◀═════════▶ │ Switch, port1  │ ◀────   │
│        └────────────────┘             └────────────────┘         │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

### 5-Node Example With VLAN and Connection

```python
nodes = [
    {"label": "RouterA, Port1", "vlan": 500, "connection": "CIR-500"},
    {"label": "RouterB, Port2", "vlan": 500, "connection": "CIR-500"},
    {"label": "RouterC, Port3", "vlan": 500, "connection": "CIR-500"},
    {"label": "RouterD, Port4", "vlan": 500, "connection": "CIR-500"},
    {"label": "RouterE, Port5", "vlan": 500, "connection": "CIR-500"},
]
star_diagram(nodes, title="5 Node Star Diagram")
```

```
┌───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                                                                                                                       │
│                                                          5 Node Star Diagram                                                          │
│                                                                                                                                       │
├───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                                                       │
│                                                               CIR-500                                                                 │
│                                                                  ╷                                                                    │
│                                                                  ╵                                                                    │
│                                                              (vlan 500)                                                               │
│                                                                  ╷                                                                    │
│                                                                  │                                                                    │
│                                                                  ▼                                                                    │
│                                                         ┌────────────────┐                                                            │
│                                                         │ RouterE, Port5 │                                                            │
│                                                         └────────────────┘                                                            │
│                                                                  ▲                                                                    │
│                                                                  ║                                                                    │
│                                                                  ║                                                                    │
│                                ┌────────────────┐                ║                 ┌────────────────┐                                 │
│  CIR-500 ──── (vlan 500) ────▶ │ RouterA, Port1 │ ◀════╦═════════╩══════════╦════▶ │ RouterD, Port4 │ ◀──── (vlan 500) ──── CIR-500   │
│                                └────────────────┘      ║                    ║      └────────────────┘                                 │
│                                                        ║                    ║                                                         │
│                                                        ║                    ║                                                         │
│                                                        ▼                    ▼                                                         │
│                                               ┌────────────────┐   ┌────────────────┐                                                 │
│                                               │ RouterB, Port2 │   │ RouterC, Port3 │                                                 │
│                                               └────────────────┘   └────────────────┘                                                 │
│                                                        ▲                    ▲                                                         │
│                                                        │                    │                                                         │
│                                                        ╵                    ╵                                                         │
│                                                    (vlan 500)           (vlan 500)                                                    │
│                                                        ╷                    ╷                                                         │
│                                                        ╵                    ╵                                                         │
│                                                     CIR-500              CIR-500                                                      │
│                                                                                                                                       │
└───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## Error Handling

- If you call `star_diagram` with fewer than 2 or more than 12 nodes, it raises a `ValueError`:
  ```
  ValueError: Not implemented: Only 2-12 nodes supported in this style
  ```

---

## Best Practices

- Use descriptive labels for each node for clarity.
- Keep connection labels concise to avoid diagram overflow.
- For large diagrams, consider adjusting your terminal width.

---

## Advanced Usage

- Integrate with CLI tools by capturing stdout.
- Use in scripts to generate diagrams for network automation reports.

---

## Contributing

See the [CONTRIBUTING](https://github.com/joshuabettigole/ascii-network-diagram/blob/main/CONTRIBUTING.md) guide for how to contribute new features, report bugs, or suggest improvements.

---

## License

MIT License. See [LICENSE](https://github.com/joshuabettigole/ascii-network-diagram/blob/main/LICENSE) for details.

---

## See Also

- [PyPI Project Page](https://pypi.org/project/ascii-network-diagram/)
- [GitHub Repository](https://github.com/joshuabettigole/ascii-network-diagram)
