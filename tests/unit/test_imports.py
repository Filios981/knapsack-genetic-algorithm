"""Każdy moduł pakietu daje się zaimportować (sprawdza też, czy zainstalowano PyQt6 i matplotlib)."""

import importlib

import pytest

MODULES = [
    "knapsack.models",
    "knapsack.data_io",
    "knapsack.validation",
    "knapsack.exact",
    "knapsack.genetic.fitness",
    "knapsack.genetic.population",
    "knapsack.genetic.selection",
    "knapsack.genetic.crossover",
    "knapsack.genetic.mutation",
    "knapsack.genetic.repair",
    "knapsack.genetic.stopping",
    "knapsack.genetic.engine",
    "knapsack.gui.app",
    "knapsack.gui.main_window",
    "knapsack.gui.items_table",
    "knapsack.gui.import_dialog",
    "knapsack.gui.params_panel",
    "knapsack.gui.results_panel",
    "knapsack.gui.chart_widget",
    "knapsack.gui.roulette_widget",
    "knapsack.gui.worker",
]


@pytest.mark.parametrize("module_name", MODULES)
def test_module_imports(module_name: str):
    importlib.import_module(module_name)
