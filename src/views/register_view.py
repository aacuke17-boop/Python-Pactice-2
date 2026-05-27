import flet as ft
from src.models import save_users, load_users, validate_email, validate_password
import bcrypt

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


def view_register(page):
    async def go_to_main():
        await page.push_route("/main")

    async def go_to_start():
        await page.push_route("/")

    label_text = ft.Text("Sign in", style=COMMON_TEXT, size=32)

    username_field = ft.TextField(
        label="Username",
        **tf_style,
        input_filter=ft.InputFilter(
            allow=True,
            regex_string=r"^[\w\s]*$",
            replacement_string=""),
    )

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
    )
    confirm_password_field = ft.TextField(
        label="Confirm password",
        **tf_style,
        input_filter=ft.InputFilter(
            allow=True,
            regex_string=r"^[\w!@#$%*]*$",
            replacement_string=""),
    )

    def sign_in():
        users = load_users()
        error_message.visible = True

        if not email_field.value or not password_field.value or not username_field.value:
            error_text.value = "Enter email, username and password."

        elif not validate_email(email_field.value):
            error_text.value = "Enter a valid email address"

        elif not validate_password(password_field.value):
            error_text.value = f"Password must contain at least 8 characters, a number and a letter."

        elif email_field.value in users:
            error_text.value = f"User with {email_field.value} email already exist. Try logging in."

        elif password_field.value != confirm_password_field.value:
            error_text.value = "Passwords do not match."

        elif len(username_field.value) >= 3:
            error_text.value = "Username must contain at least 3 characters."

        else:
            loaded_users = load_users()
            hashed_pass = bcrypt.hashpw(
                password_field.value.encode(),
                bcrypt.gensalt()
            ).decode()
            loaded_users[email_field.value] = {
                "username": username_field.value,
                "password": hashed_pass,
            }
            save_users(loaded_users)
            page.session.store.set("User", email_field.value)
            page.run_task(go_to_main)

    sing_in_button = ft.Button(
        content=ft.Text(
            value="Sign in",
            style=COMMON_TEXT,
        ),
        on_click=sign_in,
        style=COMMON_BUTTON,
    )

    error_text = ft.Text()

    error_message = ft.Container(
        bgcolor=ft.Colors.RED_600,
        padding=8,
        border_radius=8,
        content=error_text,
        visible=False,
    )

    return ft.View(
        route="/register",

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
                    center=ft.Alignment(-0.2, 0.6),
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
                                    padding=ft.Padding.only(top=8, bottom=24, left=16, right=16),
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
                                            username_field,
                                            email_field,
                                            password_field,
                                            confirm_password_field,
                                            sing_in_button,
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
