import flet as ft


class ChatBotApp(ft.Container):
    def __init__(self, pg: ft.Page):
        super().__init__()
        self.pg = pg
        self.pg.window.width = 400
        self.pg.window.height = 700
        self.pg.add(
            ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Text("Bievenido preguntame lo que quieras!")
                    ]
                ),
                expand=True,
            )
        )


ft.app(ChatBotApp)
