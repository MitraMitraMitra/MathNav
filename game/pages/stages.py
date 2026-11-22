from utils import helpers, types, ui, fonts, constants

color_black = (0, 0, 0)
color_white = (255, 255, 255)
color_dark = (237, 237, 237)
color_blue = (0, 0, 255)


class StagesPage(ui.Page):
    def __init__(self, screen):
        self.mouse_is_visible = True
        game_data = helpers.get_game_data()
        unlocked_stages = game_data["unlocked_stages"]
        ui_elements = []
        navigation_rules = []
        for unlocked_stage in unlocked_stages:
            stage_number = unlocked_stage["stage_number"]
            stage_number_fraction = 1 / len(unlocked_stages)
            stage_button_text = types.Text(
                "STAGE {}".format(stage_number), fonts.stage_font, "black", "CENTER"
            )
            pos_x = 0
            pos_y = (stage_number - 1) * stage_number_fraction
            name = (
                constants.GENERATED
                + "_"
                + stage_button_text.text.replace(" ", "_").upper()
            )
            stage_button = ui.Button(
                name,
                screen,
                pos_x,
                pos_y,
                1,
                stage_number_fraction,
                0,
                color_dark,
                0.0,
                color_dark,
                stage_button_text,
                constants.BLUE_HIGHLIGHT,
            )
            ui_elements.append(stage_button)
            levels_location = types.Location("LEVELS", stage_number, None, None)
            navigation_rules.append(types.NavigationRule(stage_button, levels_location))

        super().__init__(
            screen,
            self.mouse_is_visible,
            color_white,
            constants.STAGES_LOCATION,
            ui_elements,
            navigation_rules,
            higher_level_location=constants.MENU_LOCATION,
        )
