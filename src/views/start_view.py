import flet as ft

COMMON_BUTTON = ft.ButtonStyle(
    shape=ft.RoundedRectangleBorder(
        radius=4
    ),
    bgcolor="#ED407A",
    overlay_color={
        ft.ControlState.HOVERED: ft.Colors.with_opacity(0.1, ft.Colors.WHITE)
    },
)

COMMON_TEXT = ft.TextStyle(
    color="#FFC9D6",
    font_family="Comic Sans MS",
    size=16,
)


def view_starter(page):
    async def go_to_login():
        await page.push_route("/login")

    async def go_to_register():
        await page.push_route("/register")

    async def go_to_main():
        page.session.store.set("User", "01")
        await page.push_route("/main")

    label_text = ft.Text(
        "Tests & Questionnaires",
        size=32,
        style=COMMON_TEXT,
    )

    login_button = ft.Button(
        content=ft.Text(
            value="Login",
            style=COMMON_TEXT,
        ),
        width=120,
        on_click=go_to_login,
        style=COMMON_BUTTON,
    )

    register_button = ft.Button(
        content=ft.Text(
            value="Register",
            style=COMMON_TEXT,
        ),
        width=120,
        on_click=go_to_register,
        style=COMMON_BUTTON,
    )

    continue_anon_button = ft.Button(
        content=ft.Text(
            value="Continue anonymous",
            style=COMMON_TEXT,
        ),
        on_click=go_to_main,
        style=COMMON_BUTTON,
    )

    return ft.View(

        route="/",

        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        vertical_alignment=ft.MainAxisAlignment.CENTER,

        padding=0,

        controls=[
            ft.Container(
                bgcolor=ft.Colors.PINK_300,
                gradient=ft.RadialGradient(
                    stops=[0, 1.0],
                    radius=0.5,
                    colors=["#E9165C", "#F594B4"],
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
                                label_text,
                                ft.Container(
                                    padding=32,
                                    border_radius=8,
                                    bgcolor="#F06292",
                                    content=ft.Column(
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                        intrinsic_width=True,
                                        controls=[
                                            login_button,
                                            register_button,
                                            ft.Divider(color="#D85984", thickness=2, radius=20),
                                            continue_anon_button,
                                        ]
                                    )
                                ),
                            ]
                        )
                    ]
                )
            )
        ],
    )
