import matplotlib.pyplot as plt

class FlightVisualizer:
    """Visualizes flight parameters and highlights anomalies."""

    def __init__(self, data, anomalies):
        self.data = data
        self.anomalies = anomalies

    def plot_parameter(self, column, anomaly_key=None):
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.plot(self.data.index, self.data[column],
                color='steelblue', linewidth=0.8, label=column)

        if anomaly_key and anomaly_key in self.anomalies:
            anom = self.anomalies[anomaly_key]
            ax.scatter(anom.index, anom[column],
                      color='red', s=40, zorder=5, label='Anomaly')

        ax.set_title(f'{column} — Anomaly Detection', fontsize=13)
        ax.set_xlabel('Time index')
        ax.set_ylabel(column)
        ax.legend()
        plt.tight_layout()
        plt.savefig(f'data/{column}_anomalies.png', dpi=150)
        plt.show()
        print(f"Plot saved: data/{column}_anomalies.png")