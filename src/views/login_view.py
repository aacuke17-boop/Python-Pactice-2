import bcrypt
import flet as ft
from src.models import load_users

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

tf_style = {
    "border_color": "#D85984",
    "bgcolor": "#F991AE",
    "cursor_color": "#FFC9D6",
    "text_style": COMMON_TEXT,
    "label_style": COMMON_TEXT,
}

def view_login(page):
    async def go_to_main():
        await page.push_route("/main")

    async def go_to_start():
        await page.push_route("/")

    label_text = ft.Text("Login", style=COMMON_TEXT, size=32)

    email_field = ft.TextField(
        label="Email",
        **tf_style,
        input_filter=ft.InputFilter(
            allow=True,
            regex_string=r"^[\w@.]*$",
            replacement_string=""),
    )
    password_field = ft.TextField(
        label="Password",
        **tf_style,
        input_filter=ft.InputFilter(
            allow=True,
            regex_string=r"^[\w!@#$%*]*$",
            replacement_string=""),
        password=True,
        can_reveal_password=True,
    )

    error_text = ft.Text(
        value="",
        style=COMMON_TEXT,
    )

    error_message = ft.Container(
        bgcolor=ft.Colors.RED_600,
        padding=8,
        border_radius=8,
        content=error_text,
        visible=False,
    )

    def login():
        users = load_users()
        error_message.visible = True

        if email_field.value in users and bcrypt.checkpw(
                password_field.value.encode(),
                users[email_field.value]["password"].encode()
        ):
            page.session.store.set("User", email_field.value)
            page.run_task(go_to_main)


        elif not email_field.value or not password_field.value:
            error_text.value = (f"Please enter your{" email" if not email_field.value else ""}"
                                f"{" and" if not email_field.value and not password_field.value else ""}"
                                f"{" password" if not password_field.value else ""}.")


        elif email_field.value not in users or email_field.value == "01":
            error_text.value = f"Sorry, user with {email_field.value} email doesn't exist."

        elif not bcrypt.checkpw(
                password_field.value.encode(),
                users[email_field.value]["password"].encode()
        ):
            error_text.value = f"Incorrect password."

    login_button = ft.Button(
        content=ft.Text("Login", style=COMMON_TEXT),
        on_click=login,
        style=COMMON_BUTTON,
    )

    return ft.View(

        route="/login",

        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        vertical_alignment=ft.MainAxisAlignment.CENTER,

        padding=0,

        controls=[
            ft.Container(
                bgcolor="#F06292",
                gradient=ft.RadialGradient(
                    stops=[0, 1.0],
                    radius=0.5,
                    colors=["#E9165C", "#F594B4"],
                    center=ft.Alignment(0.2, -0.6),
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
                                    padding=ft.Padding.only(top=8,bottom=24,left=16,right=16),
                                    border_radius=8,
                                    bgcolor="#F06292",
                                    content=ft.Column(
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                        intrinsic_width=True,
                                        controls=[
                                            ft.Container(
                                                alignment=ft.Alignment.CENTER_LEFT,
                                                content=ft.IconButton(
                                                    icon=ft.Icons.ARROW_BACK,
                                                    on_click=go_to_start,
                                                    icon_color="#FFC9D6",
                                                )
                                            ),
                                            email_field,
                                            password_field,
                                            login_button,
                                        ]
                                    )
                                ),
                                error_message,
                            ]
                        )
                    ]
                )
            )
        ]
    )
