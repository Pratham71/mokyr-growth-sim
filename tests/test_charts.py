from matplotlib.figure import Figure

from src.charts import plot_cumulative_output, plot_final_comparison, plot_knowledge_evolution
from src.models import create_default_economies
from src.tables import build_final_summary_dataframe, build_history_dataframe


def test_plot_cumulative_output_returns_matplotlib_figure(history_results):
    history_df = build_history_dataframe(history_results)
    figure = plot_cumulative_output(history_df)

    assert isinstance(figure, Figure)


def test_plot_knowledge_and_summary_charts_return_figures(history_results):
    history_df = build_history_dataframe(history_results)
    summary_df = build_final_summary_dataframe(create_default_economies(), history_results)

    knowledge_figure = plot_knowledge_evolution(history_df, "Economy A")
    summary_figure = plot_final_comparison(summary_df)

    assert isinstance(knowledge_figure, Figure)
    assert isinstance(summary_figure, Figure)
