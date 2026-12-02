#程序文件Pex2_45.py
from pathlib import Path

from matplotlib import rc_file
import matplotlib.pyplot as plt
import pandas as pd


def plot_orders(transport_order=None):
    rc_file(Path(__file__).resolve().parents[1] / "matplotlibrc", use_default_template=False)
    orders = pd.read_excel("Trade.xlsx")
    orders_2012 = orders.loc[orders.Date.dt.year == 2012]

    ax1 = plt.subplot(2, 3, 1)
    proportions = orders_2012.Order_Class.value_counts(normalize=True)
    ax1.set_aspect("equal")
    ax1.pie(proportions, labels=proportions.index, autopct="%.1f%%")
    ax1.set_title("2012年各等级订单比例")

    ax2 = plt.subplot(2, 3, 2)
    monthly_sales = orders_2012.groupby(orders_2012.Date.dt.month)["Sales"].sum()
    monthly_sales.plot(ax=ax2, title="2012年各月销售趋势", legend=False)
    ax2.set_xlabel("")

    ax3 = plt.subplot(2, 3, (3, 6))
    costs = orders.groupby("Transport")["Trans_Cost"]
    labels = list(costs.groups) if transport_order is None else transport_order
    ax3.boxplot([costs.get_group(label) for label in labels])
    ax3.set_xticks(range(1, len(labels) + 1), labels)

    ax4 = plt.subplot(2, 3, (4, 5))
    ax4.hist(orders_2012.Sales, bins=40, density=True)
    ax4.set(title="2012年销售额分布图", xlabel="销售额")
    plt.savefig("figure2_45.png")
    plt.show()


if __name__ == "__main__":
    plot_orders()
