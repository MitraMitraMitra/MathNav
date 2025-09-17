from importlib import import_module


def get_level_page(location):
    stage = "stage_{}".format(location.stage_number)
    level = "level_{}".format(location.level)
    # mod = __import__("stage {}".format(location.stage_number), fromlist=["level_{}".format(location.level)])
    # print(mod.my_var)
    c = "pages.game_levels."
    print(c + stage + "." + level)
    mod = import_module(c + stage + "." + level)
    print(mod)
    return getattr(mod, "level_data")

    # from __import__("location.level)
