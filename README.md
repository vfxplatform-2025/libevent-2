# libevent 2.1.12 (Major v2)

VFX Platform 2025 compatible build package for libevent.

## Package Information

- **Package Name**: libevent
- **Version**: 2.1.12
- **Major Version**: 2
- **Repository**: vfxplatform-2025/libevent-2
- **Description**: libevent 2.1.12 built from source

## Build Instructions

```bash
rez-build -i
```

## Package Structure

```
libevent/
├── 2.1.12/
│   ├── package.py      # Rez package configuration
│   ├── rezbuild.py     # Build script
│   ├── get_source.sh   # Source download script (if applicable)
│   └── README.md       # This file
```

## Installation

When built with `install` target, installs to: `/core/Linux/APPZ/packages/libevent/2.1.12`

## Version Strategy

This repository contains **Major Version 2** of libevent. Different major versions are maintained in separate repositories:

- Major v2: `vfxplatform-2025/libevent-2`

## VFX Platform 2025

This package is part of the VFX Platform 2025 initiative, ensuring compatibility across the VFX industry standard software stack.
