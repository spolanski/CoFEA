# FEniCSx

```{contents} Table of Contents
:local:
:depth: 1
```

## Introduction

[FEniCSx](https://fenicsproject.org/) is an open-source computing platform for solving partial differential equations (PDEs) using the finite element method (FEM). It provides a Python interface for formulating and solving finite element problems. Its main components are DOLFINx, UFL, Basix and FFCx.

For further information, visit the [official FEniCS website](https://fenicsproject.org/).

## Setup and installation

The latest stable release is FEniCSx 0.12 (December 2026). Installation instructions are available on the [official download page](https://fenicsproject.org/download/).

### Conda (recommended for Linux and macOS)

Create and activate a Conda environment:

```bash
conda create -n fenicsx-env -c conda-forge fenics-dolfinx mpich pyvista python-gmsh
conda activate fenicsx-env
```

### Debian

Install using the system package manager:

```bash
sudo apt update
sudo apt install fenicsx
```

### Ubuntu

Add the official FEniCS PPA and install FEniCSx:

```bash
sudo add-apt-repository ppa:fenics-packages/fenics
sudo apt update
sudo apt install fenicsx
```

### Windows

Follow the pip installation instructions on the [official download page](https://fenicsproject.org/download/) to install DOLFINx 0.12.0.

For other installation options, including compilation from source, see the [DOLFINx README](https://github.com/FEniCS/dolfinx).

## How to use FEniCSx with Benchmarks

FEniCSx simulations are defined and executed using Python scripts. Navigate to the benchmark directory and run:

```bash
python3 benchmark.py
```

Ensure that the required mesh and configuration files are available in the benchmark directory. Results can be exported in XDMF or VTK formats and visualized using ParaView.
