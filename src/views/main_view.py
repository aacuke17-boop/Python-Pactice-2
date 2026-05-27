import flet as ft
from src.models import load_tests, save_tests, generate_id, load_users, load_results, format_r

COMMON_BUTTON = ft.ButtonStyle(
    shape=ft.RoundedRectangleBorder(
        radius=4
    ),
    bgcolor="#ED407A",
    overlay_color={
        ft.ControlState.HOVERED: ft.Colors.with_opacity(0.1, ft.Colors.WHITE)
    },
    icon_color="#FFC9D6",
)

COMMON_TEXT = ft.TextStyle(
    color="#FFC9D6",
    font_family="Comic Sans MS",
    size=16,
)

DISABLED_TEXT = ft.TextStyle(
    color="#d9a9b5",
    font_family="Comic Sans MS",
    size=16,
)


def view_main(page):
    async def go_to_edit(e):
        await page.push_route(f"/edit/{e.control.data if e.control.data else e.data}")

    async def go_to_pass(e):
        await page.push_route("/pass")

    async def logout(e):
        await page.push_route("/")
        page.session.store.remove("User")

    async def save_report(e):
        await ft.FilePicker().save_file(
            file_type=ft.FilePickerFileType.CUSTOM,
            file_name=f"{load_tests()[e.control.data]["name"]} report.csv",
            allowed_extensions=["csv"],
            src_bytes=format_r(load_results()[e.control.data], load_tests()[e.control.data]["is_test"]),
        )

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
                    leading=ft.IconButton(
                        icon=ft.Icons.CLOSE,
                        on_click=remove_self,
                        style=COMMON_BUTTON,
                    ),
                    title=ft.Text(i["name"], style=COMMON_TEXT),
                    subtitle=ft.Text(i["creator"], style=COMMON_TEXT),
                    trailing=ft.IconButton(
                        icon=ft.Icons.DOWNLOAD,
                        on_click=save_report,
                        style=COMMON_BUTTON,
                    ),
                    data=k,
                    on_click=go_to_edit,
                ),
            )
            card.content.trailing.data = card.content.data
            card.content.leading.data = card
            main_listview.content.controls.append(card)

        def create_form():
            loaded_tests = load_tests()
            loaded_tests[generate_id(loaded_tests)] = {
                "name": "Unnamed Form",
                "is_test": False,
                "questions": [],
                "creator": load_users()[page.session.store.get("User")]["username"],
            }
            save_tests(loaded_tests)
            load_forms()

        main_listview.content.controls.append(
            ft.Container(
                alignment=ft.Alignment.CENTER,
                bgcolor="#F06292",
                padding=10,
                border_radius=8,
                on_click=create_form,
                content=ft.Icon(
                    icon=ft.Icons.ADD,
                    color="#FFC9D6",
                )
            )
        )

    def remove_self(e):
        confirm = ft.AlertDialog(
            modal=True,
            title=ft.Text("Are you sure you want to permanently delete this form?", style=COMMON_TEXT,),
            content=ft.Text(value=f"{e.control.data.content.title.value}", style=COMMON_TEXT, size=20),
            bgcolor="#FF6BA1",
            actions=[
                ft.TextButton(
                    content=ft.Text(value="Yes", style=COMMON_TEXT),
                    on_click=lambda _: confirm_delete(e.control.data)
                ),
                ft.TextButton(
                    ft.Text(value="No", style=COMMON_TEXT),
                    on_click=lambda _: page.pop_dialog()
                ),
            ],
        )

        def confirm_delete(s):
            loaded_questions = load_tests()
            for test in loaded_questions.keys():
                if loaded_questions[test]["name"] == s.content.title.value:
                    loaded_questions.pop(test)
                    break
            save_tests(loaded_questions)
            load_forms()
            page.update()
            page.pop_dialog()

        page.show_dialog(confirm)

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
                                        ft.TextButton(ft.Text("Your forms", weight=ft.FontWeight.BOLD, style=DISABLED_TEXT), disabled=True),
                                        ft.TextButton(ft.Text("Pass form", weight=ft.FontWeight.BOLD, style=COMMON_TEXT),
                                                      on_click=go_to_pass),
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
