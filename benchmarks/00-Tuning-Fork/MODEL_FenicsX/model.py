import numpy as np
import ufl
import dolfinx

from mpi4py import MPI
from slepc4py import SLEPc
from dolfinx.fem.petsc import assemble_matrix


###############################################################################
# MESH
###############################################################################

msh_file = ("HEX/HEX-0-5.msh")
# msh_file = ("HEX/HEX-1-0.msh")
# msh_file = ("HEX/HEX-2-0.msh")
# msh_file = ("TET/TET-0-5.msh")
# msh_file = ("TET/TET-1-0.msh")
# msh_file = ("TET/TET-2-0.msh")

mesh_comm = MPI.COMM_WORLD
gmsh_model_rank = 0
gdim = 3

mesh_data = dolfinx.io.gmsh.read_from_msh(
    msh_file,
    mesh_comm,
    gmsh_model_rank,
    gdim
)

msh = mesh_data.mesh

tdim = msh.topology.dim
fdim = tdim - 1


###############################################################################
# MATERIAL PROPERTIES
###############################################################################

E = 207000.0    # Young Modulus (N/mm^2)
nu = 0.33       # Poisson's ratio
rho = 7.829E-09 # Density (tonne/mm^3)

lmbda = E * nu / ((1.0 + nu) * (1.0 - 2.0 * nu)) # # First Lame coefficient (N/mm^2)
mu = E / (2.0 * (1.0 + nu)) # Second Lame coefficient (N/mm^2)

###############################################################################
# FUNCTION SPACE
###############################################################################

# element_degree = 1 # Linear Lagrange elements
# quadrature_degree = 2

element_degree = 2 # Quadratic Lagrange elements
quadrature_degree = 4

V = dolfinx.fem.functionspace(msh,("Lagrange", element_degree, (gdim,)))

u = ufl.TrialFunction(V)
v = ufl.TestFunction(V)


###############################################################################
# LINEAR ELASTICITY
###############################################################################

def epsilon(u):
    return ufl.sym(ufl.grad(u))

def sigma(u):
    return (
        2.0 * mu * epsilon(u)
        + lmbda * ufl.tr(epsilon(u)) * ufl.Identity(gdim)
    )


###############################################################################
# STIFFNESS AND MASS MATRICES
###############################################################################

dx = ufl.Measure("dx", domain=msh, metadata={"quadrature_degree": quadrature_degree})
a = ufl.inner(sigma(u), epsilon(v)) * dx
m = rho * ufl.inner(u, v) * dx

# Stiffness matrix
K = assemble_matrix(dolfinx.fem.form(a))
K.assemble()

# Consistent mass matrix
M = assemble_matrix(dolfinx.fem.form(m))
M.assemble()


###############################################################################
# GENERALIZED EIGENVALUE PROBLEM
#
# K * phi = lambda * M * phi
#
# lambda = omega^2
# omega  = 2*pi*f
###############################################################################
eigensolver = SLEPc.EPS().create(mesh_comm)
eigensolver.setOperators(K, M)
eigensolver.setProblemType(
    SLEPc.EPS.ProblemType.GHEP
)

eigensolver.setType(
    SLEPc.EPS.Type.KRYLOVSCHUR
)

# Shift-and-invert transformation
st = eigensolver.getST()

st.setType(
    SLEPc.ST.Type.SINVERT
)

# Negative shift to avoid the singularity at zero
shift = -1.0e5

st.setShift(shift)

eigensolver.setTarget(-1.0)

eigensolver.setWhichEigenpairs(
    SLEPc.EPS.Which.TARGET_MAGNITUDE
)

# Six rigid-body modes (3 translations + 3 rotations) + five elastic modes = 11
eigensolver.setDimensions(nev=11)

eigensolver.setTolerances(
    tol=1e-9,
    max_it=1000
)

# Solve
eigensolver.solve()


###############################################################################
# RESULTS
###############################################################################

nconv = eigensolver.getConverged()
reason = eigensolver.getConvergedReason()

if mesh_comm.rank == 0:

    print("\n" + "=" * 65)
    print("FREE VIBRATION MODAL ANALYSIS")
    print("=" * 65)

    print(f"Converged eigenvalues: {nconv}")
    print(f"Convergence reason: {reason}")

    print("-" * 65)

    if nconv == 0:
        print("WARNING: No eigenvalues converged.")

    print(
        f"{'Mode':<10}"
        f"{'Eigenvalue [s^-2]':<25}"
        f"{'Frequency [Hz]':<20}"
    )

    print("-" * 65)


vr, vi = K.createVecs()

for i in range(nconv):

    eigval = eigensolver.getEigenpair(i, vr, vi)
    eigval = eigval.real
    omega = np.sqrt(max(eigval, 0.0))
    frequency = omega / (2.0 * np.pi)

    if mesh_comm.rank == 0:

        print(
            f"{i + 1:<10}"
            f"{eigval:<25.6e}"
            f"{frequency:<20.6f}"
        )

if mesh_comm.rank == 0:
    print("=" * 65)