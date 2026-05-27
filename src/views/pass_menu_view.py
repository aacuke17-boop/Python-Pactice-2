import flet as ft
from src.models import load_tests


COMMON_TEXT = ft.TextStyle(
    font_family="Comic Sans MS",
    color="#FFC9D6",
    size=16,
)

DISABLED_TEXT = ft.TextStyle(
    color="#d9a9b5",
    font_family="Comic Sans MS",
    size=16,
)


def view_pass_menu(page):
    async def go_to_pass(e):
        await page.push_route(f"/pass/{e.control.data}")

    async def go_to_main():
        await page.push_route("/main")

    async def logout(e):
        await page.push_route("/")
        page.session.store.remove("User")

    main_listview = ft.Container(
        expand=True,
        padding=ft.Padding.only(left=32, right=32, top=0, bottom=12),
        clip_behavior=ft.ClipBehavior.HARD_EDGE,
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
        )
    )

    def load_forms():
        main_listview.content.controls.clear()
        for k, i in load_tests().items():
            card = ft.Container(
                bgcolor="#F06292",
                padding=0,
                height=80,
                border_radius=8,
                alignment=ft.Alignment.CENTER,
                content=ft.ListTile(
                    title=ft.Text(i["name"], style=COMMON_TEXT),
                    subtitle=ft.Text(i["creator"], style=COMMON_TEXT),
                    data=k,
                    on_click=go_to_pass,
                ),
            )
            main_listview.content.controls.append(card)

    load_forms()

    return ft.View(

        route="/main",
        can_pop=False,

        padding=0,
        spacing=0,

        controls=[
            ft.Container(
                image=ft.DecorationImage(
                    src="Dotted_pattern.jpg",
                    scale=10,
                    repeat=ft.ImageRepeat.REPEAT,
                ),
                expand=True,
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                    expand=True,
                    controls=[
                        ft.Column(
                            expand=True,
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            alignment=ft.MainAxisAlignment.CENTER,
                            controls=[
                                ft.AppBar(
                                    title=ft.Text(weight=ft.FontWeight.BOLD, style=COMMON_TEXT, value="Tests & Questionnaires", size=24),
                                    automatically_imply_leading=False,
                                    bgcolor="#ED407A",
                                    actions=[
                                        ft.TextButton(ft.Text("Your forms", weight=ft.FontWeight.BOLD, style=COMMON_TEXT), on_click=go_to_main),
                                        ft.TextButton(ft.Text("Pass form", weight=ft.FontWeight.BOLD, style=DISABLED_TEXT), disabled=True),
                                        ft.IconButton(
                                            icon=ft.Icons.LOGOUT,
                                            on_click=logout,
                                            icon_color="#FFC9D6",
                                        )
                                    ],
                                ),
                                ft.Divider(height=0, color="#D85984", thickness=2),
                                main_listview
                            ]
                        )
                    ]
                )
            )
        ]
    )
