<!-- For a service, module or folder. Translate headings to the repo's language. Include only sections sourced from the repo; remove comments and empty sections. -->
# <Service / module name>

<What it does and why it exists, in 1–3 sentences.>

## Overview
<How it fits in the system; dependencies on other services/modules.>

## Run it
```<shell>
<start>
<stop>
```

## Configuration
| Variable / setting | Description | Default |
|---|---|---|
| `<NAME>` | <what it does> | `<value or required>` |

<!-- Multi-service compose stack: replace Ports/Volumes lines with the tables below and keep shared config once. -->
### Services
| Service | Image | Ports (host→container) | Role | Depends on |
|---|---|---|---|---|
| `<name>` | `<image:tag>` | `<h:c>` | <role> | <services> |

### Volumes
| Host path | Container path | Used by | Purpose |
|---|---|---|---|
| `<path>` | `<path>` | <services> | <what is stored> |

## Operations  <!-- only if derivable from the repo -->
- **Logs / health:** <how to check>
- **Update / backup:** <steps>

## Troubleshooting  <!-- only if derivable from the repo -->
| Symptom | Likely cause | Fix |
|---|---|---|
| <symptom> | <cause> | <fix> |

---
<!-- Short block for the parent README (3–5 lines): -->
### <Name>
<One-line purpose.> Details: [<folder>/README.md](<relative link>).
