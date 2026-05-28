import flet as ft
from src.models import load_tests, save_tests
from src.models import validate_save_form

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

cb_style = {
    "active_color": "#ED407A",
    "check_color": "#FFC9D6",
    "label_style": COMMON_TEXT,
}

tf_style = {
    "border_color": "#D85984",
    "bgcolor": "#fc7ea1",
    "cursor_color": "#FFC9D6",
    "text_style": COMMON_TEXT,
    "label_style": COMMON_TEXT,
}


def view_edit(page, form):
    async def go_to_pass():
        await page.push_route("/pass")

    async def go_to_main():
        await page.push_route("/main")

    async def logout(e):
        await page.push_route("/")
        page.session.store.remove("User")

    def save_form():
        if not validate_save_form(form_container):
            loaded_tests = load_tests()
            loaded_tests[form] = {
                "name": form_name_textfield.value,
                "is_test": is_test_checkbox.value,
                "questions": [
                    {
                        "question": q.content.controls[0].controls[0].value,
                        "answers": {
                            ca.label: ca.label.lower() for ca in q.content.controls[1:-2] if "Checkbox" in str(ca)
                        },
                        "correct_answers": [
                            ca.label for ca in q.content.controls[1:-2] if "Checkbox" in str(ca) and ca.value
                        ] if is_test_checkbox.value else []
                    } for q in form_container.content.controls[1:-1]
                ],
                "creator": loaded_tests[form]["creator"],
            }
            save_tests(loaded_tests)
            page.show_dialog(
                ft.SnackBar(
                    content=ft.Text(
                        value=f"{loaded_tests[form]['name']} successfully saved.",
                        style=COMMON_TEXT,
                    ),
                    duration=1000,
                    bgcolor="#FF6BA1",
                )
            )
        else:
            page.show_dialog(
                ft.SnackBar(
                    content=ft.Text(
                        value=validate_save_form(form_container),
                        style=COMMON_TEXT,
                    ),
                    duration=1000,
                    bgcolor=ft.Colors.RED_600,
                )
            )

    def turn_answers(e):  # Works
        # for every question container
        for i in e.control.data.content.controls[1:-1]:
            i.visible = not i.visible

    def turn_test(e):  # Works
        # for every question container
        for q in form_container.content.controls[1:-1]:
            q.content.controls[-1].visible = e.control.value

    def render_questions():  # Works
        form_container.content.controls[1:-1].clear()
        for question in load_tests()[form]["questions"]:
            add_question(question["question"], question["answers"], question["correct_answers"])

    def remove_question(e):  # Works(Most times)
        form_container.content.controls.remove(e.control.data)

    def add_question(question="", answers=None, right_answers=None):  # Works
        question_container = ft.Container(
            padding=16,
            bgcolor="#F06292",
            border_radius=8,
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Row(
                        alignment=ft.MainAxisAlignment.END,
                        controls=[
                            ft.TextField(
                                value=question if type(question) == type("") else "",
                                expand=True,
                                **tf_style,
                            ),
                            remove_question_button := ft.IconButton(
                                icon=ft.Icons.CLOSE,
                                on_click=remove_question,
                                style=COMMON_BUTTON,
                            ),
                        ]
                    ),
                    add_button := ft.IconButton(
                        icon=ft.Icons.ADD,
                        on_click=lambda e: add_answer(e.control.data),
                        style=COMMON_BUTTON,
                    ),
                    turn_answers_button := ft.Button(
                        content=ft.Text(
                            value="Right answers",
                            style=COMMON_TEXT,
                        ),
                        visible=is_test_checkbox.value,
                        on_click=turn_answers,
                        style=COMMON_BUTTON,
                    )
                ]
            )
        )
        remove_question_button.data = question_container
        add_button.data = question_container
        turn_answers_button.data = question_container
        if answers:
            for k in answers.keys():
                add_answer(question_container, k, k in right_answers)

        form_container.content.controls.insert(-1, question_container)

    def remove_answer(e):  # Works(When less then 5 answers)
        question_container = e.control.data[1]
        new_els = [i for i in question_container.content.controls if i not in e.control.data[0]]
        question_container.content.controls.clear()
        question_container.content.controls.extend(new_els)

    def answer_sync(e):  # Works
        e.control.data.label = e.control.value

    def add_answer(c=None, k=None, r=False):  # Works
        answer_row = ft.Row(
            controls=[
                answer_tf := ft.TextField(value=k if k else "", on_change=answer_sync, **tf_style),
                remove_button := ft.IconButton(icon=ft.Icons.REMOVE, on_click=lambda e: remove_answer(e),
                                               style=COMMON_BUTTON),
            ]
        )
        answer_checkbox = ft.Checkbox(visible=False, label=k if k else "", value=r, **cb_style)
        answer_tf.data = answer_checkbox
        remove_button.data = [[answer_row, answer_checkbox], c]
        c.content.controls.insert(-2, answer_row)
        c.content.controls.insert(-2, answer_checkbox)

    form_container = ft.Container(
        expand=True,
        padding=16,
        clip_behavior=ft.ClipBehavior.HARD_EDGE,
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            controls=[
                form_name_container := ft.Container(
                    padding=8,
                    border_radius=8,
                    bgcolor="#FF6BA1",
                    content=ft.Row(
                        controls=[
                            form_name_textfield := ft.TextField(
                                value=load_tests()[form]["name"],
                                **tf_style,
                            ),
                            ft.Column(
                                controls=[
                                    is_test_checkbox := ft.Checkbox(
                                        label="Test",
                                        value=load_tests()[form]["is_test"],
                                        on_change=turn_test,
                                        **cb_style,
                                    ),
                                    save_form_button := ft.Button(
                                        content=ft.Text(
                                            value="Save",
                                            style=COMMON_TEXT,
                                        ),
                                        on_click=save_form,
                                        style=COMMON_BUTTON,
                                    )
                                ]
                            )
                        ]
                    )
                ),
                add_question_button := ft.Container(
                    on_click=add_question,
                    alignment=ft.Alignment.CENTER,
                    bgcolor="#F06292",
                    padding=10,
                    border_radius=8,
                    content=ft.Icon(
                        icon=ft.Icons.ADD,
                        color="#FFC9D6",
                    ),
                )
            ]
        )
    )
    render_questions()

    return ft.View(

        route="/edit",

        padding=0,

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
                                    title=ft.Text(weight=ft.FontWeight.BOLD, style=COMMON_TEXT,
                                                  value="Tests & Questionnaires", size=24),
                                    automatically_imply_leading=False,
                                    bgcolor="#ED407A",
                                    actions=[
                                        ft.TextButton(
                                            ft.Text("Your forms", weight=ft.FontWeight.BOLD, style=COMMON_TEXT),
                                            on_click=go_to_main),
                                        ft.TextButton(
                                            ft.Text("Pass form", weight=ft.FontWeight.BOLD, style=COMMON_TEXT),
                                            on_click=go_to_pass),
                                        ft.IconButton(
                                            icon=ft.Icons.LOGOUT,
                                            on_click=logout,
                                            icon_color="#FFC9D6",
                                        )
                                    ],
                                ),
                                ft.Divider(height=0, color="#D85984", thickness=2),
                                form_container,
                            ]
                        )
                    ]
                )
            )
        ]
    )
