from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgb

# -- Constants -------------------------------------------------------------------------
# Geopackage import path
path_gpkg = Path('/project/data/python_input/Verbiss_mit_Wildlebensraum_Infos.gpkg')

ALT_CATEGORY_NAMES = (
    'Gefährung einzelner oder mehrer Baumarten',
    'keine Gefährdung einzelner oder mehrer Baumarten',
    'nicht beurteilt',
)

# -- Functions -------------------------------------------------------------------------
def bar_plot(
    dataframe,
    figsize: tuple[float, float] = (9.2, 5),
    bar_height: float = 0.75
):
    """
    Parameters
    ----------
    dataframe : pandas.DataFrame or pandas.Series
        Rows are plot labels and columns contain values for each category. A
        Series selected by row label is also accepted as a single-row input.
    """

    category_names = ['sehr stark', 'stark', 'mittelstark', 'schwach', 'nicht beurteilt']
    
    # handle 1d dataframe being passed to function
    if dataframe.ndim == 1:
        dataframe = dataframe.to_frame().T
    
    dataframe = dataframe[[30, 20, 10, 90, 0]] # reorder dataframe for plot

    labels = dataframe.index

    category_colors = {
        'sehr stark': '#C0392B',
        'stark': '#E67E22',
        'mittelstark': '#F1C40F',
        'schwach': '#2E8B57',
        'nicht beurteilt': '#808080',
    }

    data = np.atleast_2d(dataframe.to_numpy())

    # round data
    data = data.round(2)  
    row_sums = data.sum(axis=1)

    # make sure percentages sum up to 1 again after rounding
    column_index_to_adjust = 2 # column to shove remainder into: 2 = 'mittelstark'
    for row_idx in np.arange(data.shape[0]):
        if row_sums[row_idx] == 0.99:
            data[row_idx, column_index_to_adjust] += 0.01

        elif row_sums[row_idx] == 1.01:
                    data[row_idx, column_index_to_adjust] -= 0.01
                
    data_cum = data.cumsum(axis=1)

    # prepare plot
    fig, ax = plt.subplots(figsize=figsize)
    ax.invert_yaxis()
    ax.set_xlim(0, 1)
    x_ticks = np.linspace(0, 1, 6)
    ax.set_xticks(x_ticks, labels=[f'{tick:.0%}' for tick in x_ticks])

    for i, colname in enumerate(category_names):
        color = category_colors[colname]
        widths = data[:, i]
        starts = data_cum[:, i] - widths
        rects = ax.barh(labels, widths, left=starts, height=bar_height,
                        label=colname, color=color)

        r, g, b = to_rgb(color)
        text_color = 'white' if r * g * b < 0.5 else 'darkgrey'
        percentage_labels = [
            label if label != '0%' else ''
            for label in (f'{width * 100:.0f}%' for width in widths)
        ]
        ax.bar_label(rects, labels=percentage_labels, label_type='center',
                     color=text_color)
    ax.legend(ncols=len(category_names), bbox_to_anchor=(0, 1),
              loc='lower left', fontsize='small')

    return fig, ax

def bar_plot_alt(
    dataframe,
    figsize: tuple[float, float] = (9.2, 5),
    bar_height: float = 0.75
):
    """
    Alternate categorization with only 3 categories.

    Parameters
    ----------
    dataframe : pandas.DataFrame or pandas.Series
        Rows are plot labels and columns contain values for the three alternate
        categories. A Series selected by row label is also accepted as a
        single-row input.
    """

    category_names = ALT_CATEGORY_NAMES

    # handle 1d dataframe being passed to function
    if dataframe.ndim == 1:
        dataframe = dataframe.to_frame().T

    dataframe = dataframe[list(category_names)]

    labels = dataframe.index

    category_colors = {
        category_names[0]: "#F1C40F",
        category_names[1]: '#2E8B57',
        'nicht beurteilt': '#808080',
    }

    data = np.atleast_2d(dataframe.to_numpy())

    # round data
    data = data.round(2)
    row_sums = data.sum(axis=1)

    # make sure percentages sum up to 1 again after rounding
    column_index_to_adjust = 1
    for row_idx in np.arange(data.shape[0]):
        if row_sums[row_idx] == 0.99:
            data[row_idx, column_index_to_adjust] += 0.01

        elif row_sums[row_idx] == 1.01:
                    data[row_idx, column_index_to_adjust] -= 0.01

    data_cum = data.cumsum(axis=1)

    # prepare plot
    fig, ax = plt.subplots(figsize=figsize)
    ax.invert_yaxis()
    ax.set_xlim(0, 1)
    x_ticks = np.linspace(0, 1, 6)
    ax.set_xticks(x_ticks, labels=[f'{tick:.0%}' for tick in x_ticks])

    for i, colname in enumerate(category_names):
        color = category_colors[colname]
        widths = data[:, i]
        starts = data_cum[:, i] - widths
        rects = ax.barh(labels, widths, left=starts, height=bar_height,
                        label=colname, color=color)

        r, g, b = to_rgb(color)
        text_color = 'white' if r * g * b < 0.5 else 'darkgrey'
        percentage_labels = [
            label if label != '0%' else ''
            for label in (f'{width * 100:.0f}%' for width in widths)
        ]
        ax.bar_label(rects, labels=percentage_labels, label_type='center',
                     color=text_color)
    ax.legend(ncols=len(category_names), bbox_to_anchor=(0, 1),
              loc='lower left', fontsize='small')

    return fig, ax

# -- Main Script ------------------------------------------------------------------------

# -- Reading and Preparing Data --
gpd_verbiss = gpd.read_file(path_gpkg)

# List aggregated areas for each 'verbiss'-category (horizontal axis 1) 
# and each 'wildlebensraum_fid' (vertical axis 0)
pivot_verbiss = gpd_verbiss.pivot_table(
    index="wildlebensraum_Name",
    columns="verbiss",
    values="fl_ha",
    aggfunc=sum,
    fill_value=0
)

# Normalize area-based pivot table to get relative measures (percentages)
total_area_per_wlr = gpd_verbiss.groupby("wildlebensraum_Name")["fl_ha"].sum()
pivot_verbiss_normalized = pivot_verbiss.div(total_area_per_wlr, axis=0)

print("Pivot Table:")
print(pivot_verbiss_normalized)

pivot_verbiss_alt = pivot_verbiss_normalized[[30, 20]].sum(axis=1).to_frame(
    name=ALT_CATEGORY_NAMES[0]
)
pivot_verbiss_alt[ALT_CATEGORY_NAMES[1]] = pivot_verbiss_normalized[
    [10, 90]
].sum(axis=1)
pivot_verbiss_alt[ALT_CATEGORY_NAMES[2]] = pivot_verbiss_normalized[0]




# -- Plotting ---------------------------------------------------------------------------

# -- 5 category plots --
# Plot Summary plot
fig, ax = bar_plot(pivot_verbiss_normalized, figsize=(9.2, 5))
fig.suptitle("Problemflächenanteile", fontsize=16)
save_path = Path(__file__).parent / 'plots/kategorien_detailliert' / 'verbiss_summary.png'
fig.savefig(save_path, bbox_inches='tight')
plt.close(fig)

print(f"Plot saved to {save_path}")

# Plot single bar graphs
for index in pivot_verbiss_normalized.index:
    dataframe_single_index = pivot_verbiss_normalized.loc[index]

    fig, ax = bar_plot(
        dataframe_single_index, 
        figsize=(9.2, 0.5),
        bar_height=0.4
    )
    ax.margins(y=0.2)

    save_path = Path(__file__).parent / 'plots/kategorien_detailliert' / f"verbiss_{index}.png"
    fig.savefig(save_path, bbox_inches='tight')
    plt.close(fig)

    print(f"Plot saved to {save_path}")


# -- 3 categoriy plots --
# Plot Summary plot
fig, ax = bar_plot_alt(pivot_verbiss_alt, figsize=(9.2, 5))
fig.suptitle("Problemflächenanteile", fontsize=16)
save_path = Path(__file__).parent / 'plots/kategorien_zusammengefasst' / 'verbiss_summary.png'
fig.savefig(save_path, bbox_inches='tight')
plt.close(fig)

print(f"Plot saved to {save_path}")

# Plot single bar graphs
for index in pivot_verbiss_alt.index:
    dataframe_single_index = pivot_verbiss_alt.loc[index]

    fig, ax = bar_plot_alt(
        dataframe_single_index,
        figsize=(9.2, 0.5),
        bar_height=0.4
    )
    ax.margins(y=0.2)

    save_path = Path(__file__).parent / 'plots/kategorien_zusammengefasst' / f"verbiss_{index}.png"
    fig.savefig(save_path, bbox_inches='tight')
    plt.close(fig)

    print(f"Plot saved to {save_path}")