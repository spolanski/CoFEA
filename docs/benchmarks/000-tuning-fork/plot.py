import matplotlib
import matplotlib.pyplot as plt
plt.close('all')
import pandas as pd
import numpy as np


def mesh_study_tetrahedral():
    plot_title = 'Tetrahedral mesh comparison'
    file_name = 'tet-comparison.png'
    results = pd.read_csv('results.csv')

    lin_type = results['Mesh type'] == 'Linear-Tet'
    quad_type = results['Mesh type'] == 'Quad-Tet'
    mesh_type = results[lin_type | quad_type]

    zipped = zip(mesh_type['Mesh type'], mesh_type['Size'])
    labels = ["{} {}mm".format(i[0], i[1]) for i in zipped]

    ccx_values = mesh_type['Calculix'].tolist()
    code_aster_values = mesh_type['Code_Aster'].tolist()
    elmer_values = mesh_type['Elmer'].tolist()
    getfem_values = mesh_type['GetFEM'].tolist()
    fenicsx_values = mesh_type['FenicsX'].tolist()

    x = np.arange(len(labels))

    width = 0.15
    n_codes = 5
    offsets = (np.arange(n_codes) - (n_codes - 1) / 2) * width

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.bar(x + offsets[0], ccx_values, width, label='Calculix')
    ax.bar(x + offsets[1], code_aster_values, width, label='Code_Aster')
    ax.bar(x + offsets[2], elmer_values, width, label='Elmer')
    ax.bar(x + offsets[3], getfem_values, width, label='GetFEM')
    ax.bar(x + offsets[4], fenicsx_values, width, label='FEniCSx')

    target_value_x = [
        -0.5 - width,
        len(mesh_type) - 0.5 + width
    ]

    ax.plot(target_value_x, 440.0 * np.ones_like(target_value_x),
            c='black', ls='dashed', label='Target 440Hz')

    ax.set_ylabel('Frequency [Hz]')
    ax.set_title(plot_title)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.legend(facecolor='white', framealpha=1)

    props = {"rotation": 30}
    plt.setp(ax.get_xticklabels(), **props)

    ax.grid(color='gray', linestyle='-.', linewidth=0.5)
    fig.tight_layout()
    fig.savefig(file_name)
    plt.show()


def mesh_study_hexahedral():
    plot_title = 'Hexahedral mesh comparison'
    file_name = 'hex-comparison.png'
    results = pd.read_csv('results.csv')

    lin_type = results['Mesh type'] == 'Linear-Hex'
    quad_type = results['Mesh type'] == 'Quad-Hex'
    mesh_type = results[lin_type | quad_type]

    zipped = zip(mesh_type['Mesh type'], mesh_type['Size'])
    labels = ["{} {}mm".format(i[0], i[1]) for i in zipped]

    ccx_values = mesh_type['Calculix'].tolist()
    code_aster_values = mesh_type['Code_Aster'].tolist()
    elmer_values = mesh_type['Elmer'].tolist()
    getfem_values = mesh_type['GetFEM'].tolist()
    fenicsx_values = mesh_type['FenicsX'].tolist()

    x = np.arange(len(labels))

    width = 0.15
    n_codes = 5
    offsets = (np.arange(n_codes) - (n_codes - 1) / 2) * width

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.bar(x + offsets[0], ccx_values, width, label='Calculix')
    ax.bar(x + offsets[1], code_aster_values, width, label='Code_Aster')
    ax.bar(x + offsets[2], elmer_values, width, label='Elmer')
    ax.bar(x + offsets[3], getfem_values, width, label='GetFEM')
    ax.bar(x + offsets[4], fenicsx_values, width, label='FEniCSx')

    target_value_x = [
        -0.5 - width,
        len(mesh_type) - 0.5 + width
    ]

    ax.plot(target_value_x, 440.0 * np.ones_like(target_value_x),
            c='black', ls='dashed', label='Target 440Hz')

    ax.set_ylabel('Frequency [Hz]')
    ax.set_title(plot_title)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.legend(facecolor='white', framealpha=1)

    props = {"rotation": 30}
    plt.setp(ax.get_xticklabels(), **props)

    ax.grid(color='gray', linestyle='-.', linewidth=0.5)
    fig.tight_layout()
    fig.savefig(file_name)
    plt.show()


def code_comparison():
    plot_title = 'Code comparison'
    file_name = 'code-comparison.png'
    results = pd.read_csv('results_comparison.csv')

    labels = ['Mode: ' + str(i) for i in range(1, 6)]

    ccx_values = results['Calculix'].tolist()
    code_aster_values = results['Code_Aster'].tolist()
    elmer_values = results['Elmer'].tolist()
    getfem_values = results['GetFEM'].tolist()
    fenicsx_values = results['FenicsX'].tolist()
    commercial = results['Commercial code'].tolist()
    mofem = results['MoFEM'].tolist()

    x = np.arange(len(labels))

    width = 0.12
    n_codes = 7
    offsets = (np.arange(n_codes) - (n_codes - 1) / 2) * width

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.bar(x + offsets[0], ccx_values, width, label='Calculix')
    ax.bar(x + offsets[1], code_aster_values, width, label='Code_Aster')
    ax.bar(x + offsets[2], elmer_values, width, label='Elmer')
    ax.bar(x + offsets[3], commercial, width, label='Commercial')
    ax.bar(x + offsets[4], mofem, width, label='MoFEM')
    ax.bar(x + offsets[5], getfem_values, width, label='GetFEM')
    ax.bar(x + offsets[6], fenicsx_values, width, label='FEniCSx')

    ax.set_ylabel('Frequency [Hz]')
    ax.set_title(plot_title)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.legend(facecolor='white', framealpha=1)

    props = {"rotation": 0}
    plt.setp(ax.get_xticklabels(), **props)

    ax.grid(color='gray', linestyle='-.', linewidth=0.5)
    fig.tight_layout()
    fig.savefig(file_name)
    plt.show()


if __name__ == "__main__":
    mesh_study_tetrahedral()
    mesh_study_hexahedral()
    code_comparison()