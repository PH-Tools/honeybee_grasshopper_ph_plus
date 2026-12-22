from __future__ import absolute_import

import importlib.util
import sys
from pathlib import Path
from types import ModuleType, SimpleNamespace

import pytest


@pytest.fixture
def report(monkeypatch):
    """The Thermal Bridge report worker, loaded with its Rhino and Honeybee imports stubbed."""
    stubs = {
        "ladybug_rhino.fromgeometry": ("from_face3d", "from_linesegment3d", "from_polyline3d"),
        "honeybee": ("model",),
        "honeybee_energy_ph.construction": ("thermal_bridge",),
        "ph_gh_component_io": ("gh_io",),
    }
    for name, attributes in stubs.items():
        module = ModuleType(name)
        for attribute in attributes:
            setattr(module, attribute, None)
        monkeypatch.setitem(sys.modules, name, module)

    path = Path(__file__).parents[1] / "honeybee_ph_plus_rhino/gh_compo_io/reporting/build_thermal_bridges.py"
    spec = importlib.util.spec_from_file_location("build_thermal_bridges_under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.GHCompo_CreateThermalBridges(None, None, None, None, None, None, None)


def _model(model_ph_properties):
    return SimpleNamespace(properties=SimpleNamespace(ph=model_ph_properties))


def test_groups_the_models_thermal_bridges_by_name(report):
    class ModelPhPropertiesV2(object):
        sill, jamb_1, jamb_2 = [SimpleNamespace(display_name=n) for n in ("Sill", "Jamb", "Jamb")]

        @property
        def thermal_bridges(self):
            return {"a": self.sill, "b": self.jamb_1, "c": self.jamb_2}

    ph = ModelPhPropertiesV2()

    groups = report.get_all_tb_groups_from_model(_model(ph))

    assert groups == {"Sill": [ph.sill], "Jamb": [ph.jamb_1, ph.jamb_2]}


def test_honeybee_ph_v1_is_refused_with_the_remedy(report):
    class ModelPhPropertiesV1(object):
        pass

    with pytest.raises(Exception, match="needs Honeybee-PH 2.0 or newer.*releases/latest"):
        report.get_all_tb_groups_from_model(_model(ModelPhPropertiesV1()))


def test_an_error_inside_honeybee_ph_is_not_reported_as_an_old_version(report):
    class ModelPhPropertiesWithConflict(object):
        @property
        def thermal_bridges(self):
            raise AttributeError("a fault inside Honeybee-PH")

    with pytest.raises(AttributeError, match="a fault inside Honeybee-PH"):
        report.get_all_tb_groups_from_model(_model(ModelPhPropertiesWithConflict()))
