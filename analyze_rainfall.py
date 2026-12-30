import matplotlib.pyplot as plt
import pandas as pd


def main() -> None:
    df = pd.read_csv("rainfall_sample.csv")

    total_rainfall = df["Rainfall_mm"].sum()
    avg_rainfall = df["Rainfall_mm"].mean()
    peak_row = df.loc[df["Rainfall_mm"].idxmax()]

    monsoon_months = ["Jun", "Jul", "Aug", "Sep"]
    monsoon_share = (
        df[df["Month"].isin(monsoon_months)]["Rainfall_mm"].sum() / total_rainfall * 100
    )

    print(f"Total annual rainfall: {total_rainfall:.1f} mm")
    print(f"Monthly average: {avg_rainfall:.1f} mm")
    print(f"Peak month: {peak_row['Month']} ({peak_row['Rainfall_mm']:.1f} mm)")
    print(f"Monsoon (Jun-Sep) share: {monsoon_share:.1f}%")

    fig, ax = plt.subplots(figsize=(8.5, 4.5), dpi=150)
    bars = ax.bar(df["Month"], df["Rainfall_mm"], color="#2b6cb0")
    bars[df["Rainfall_mm"].idxmax()].set_color("#0f2544")

    ax.set_title("Monthly Rainfall Distribution — Peak in July")
    ax.set_xlabel("Month")
    ax.set_ylabel("Rainfall (mm)")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.set_axisbelow(True)

    plt.tight_layout()
    plt.savefig("rainfall_chart.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    main()
