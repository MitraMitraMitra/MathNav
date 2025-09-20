from importlib import import_module


def get_level_page(location):
    stage = "stage_{}".format(location.stage_number)
    level = "level_{}".format(location.level)
    c = "pages.game_levels."
    mod = import_module(c + stage + "." + level)
    return getattr(mod, "LevelPage")
