from utils import helpers, types, ui, fonts, constants

color_white = (255, 255, 255)
color_blue = (0, 0, 255)


class LevelsPage(ui.Page):
    def __init__(self, screen, location):
        self.mouse_is_visible = True
        game_data = helpers.get_game_data()
        stage = [
            stage
            for stage in game_data["unlocked_stages"]
            if stage["stage_number"] == location.stage_number
        ][0]
        unlocked_levels = stage["unlocked_levels"]
        ui_elements = []
        navigation_rules = []
        for level_index in range(0, len(unlocked_levels)):
            level_button_text = types.Text(
                unlocked_levels[level_index].upper(),
                fonts.level_font,
                "black",
                "CENTER",
            )
            level_fraction = 1 / len(unlocked_levels)
            pos_x = 0
            pos_y = level_index * level_fraction
            border_width_prop = 0
            border_color = constants.LIGHT_GRAY
            fill_color = constants.LIGHT_GRAY
            name = constants.GENERATED + "_" + level_button_text.text.upper()
            level_button = ui.Button(
                name,
                screen,
                pos_x,
                pos_y,
                1,
                level_fraction,
                border_width_prop,
                border_color,
                0.0,
                fill_color,
                level_button_text,
                constants.BLUE_HIGHLIGHT,
            )
            ui_elements.append(level_button)
            level_location = types.Location(
                "GAME_LEVEL", location.stage_number, unlocked_levels[level_index], None
            )
            loading_location = types.Location("LOADING", None, None, level_location)
            navigation_rules.append(
                types.NavigationRule(level_button, loading_location)
            )

        super().__init__(
            screen,
            self.mouse_is_visible,
            color_white,
            location,
            ui_elements,
            navigation_rules,
            higher_level_location=constants.STAGES_LOCATION,
        )
