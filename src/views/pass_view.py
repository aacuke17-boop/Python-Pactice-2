import flet as ft

from src.models.work_with_json import load_tests, load_users, load_results, save_results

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


def view_pass(page, form):
    async def go_to_pass(e):
        await page.push_route("/pass")

    async def go_to_main():
        await page.push_route("/main")

    async def logout(e):
        await page.push_route("/")
        page.session.store.remove("User")

    loaded_form = load_tests()[form]

    def calculate_result():
        result = 0
        all_answers = []
        for question in questions_column.controls:
            right_answers = [a.label for a in question.content.controls[1:len(question.content.controls)] if a.data]
            wrong_answers = [a.label for a in question.content.controls[1:len(question.content.controls)] if not a.data]
            chosen_answers = [a.label for a in question.content.controls[1:len(question.content.controls)] if a.value]
            all_answers.append(chosen_answers)
            question_result = 0
            for answer in chosen_answers:
                if answer in right_answers:
                    question_result += 1 / len(right_answers)
                else:
                    question_result -= 1 / len(wrong_answers)
            result += question_result
        result = round((result / len(questions_column.controls)) * 12, 2)
        if loaded_form["is_test"]:
            attempt = {
                "user": load_users()[page.session.store.get("User")]["username"],
                "answers": all_answers,
                "mark": result if result > 0 else 0,
            }
        else:
            attempt = {
                "user": load_users()[page.session.store.get("User")]["username"],
                "answers": all_answers,
            }
        loaded_results = load_results()
        if form in loaded_results.keys():
            loaded_results[form].append(attempt)
        else:
            loaded_results[form] = [attempt]
        result_modal = ft.AlertDialog(
            title=ft.Text(value="Your result", style=COMMON_TEXT, size=32),
            bgcolor="#FF6BA1",
            content=ft.Column(
                scroll=ft.ScrollMode.AUTO,
                controls=[
                             ft.Container(
                                 padding=16,
                                 border_radius=8,
                                 bgcolor="#ED407A",
                                 content=ft.Column(
                                     controls=[
                                         ft.Text(value=q.content.controls[0].content.controls[0].value,
                                                 style=COMMON_TEXT, size=18),
                                         ft.Row(
                                             controls=[
                                                 ft.Text(
                                                     value=f"{"✓" if ans.value else ""}{ans.label}",
                                                     style=COMMON_TEXT,
                                                     color="#b00000" if not ans.data else "#32b000",
                                                 ) for ans in q.content.controls[1:len(q.content.controls)]
                                             ]
                                         )
                                     ]
                                 )
                             ) for q in questions_column.controls  # for question container
                         ] + [
                             ft.Text(
                                 value=f"Mark: {result if result > 0 else 0}/12",
                                 style=COMMON_TEXT,
                                 size=24,
                             )
                         ]
            ),
            alignment=ft.Alignment.CENTER,
            on_dismiss=go_to_pass,
        )
        redeemed_modal = ft.AlertDialog(
            title=ft.Text(value="Your result saved", style=COMMON_TEXT, size=32),
            bgcolor="#FF6BA1",
            content=ft.Text(value=f"Thanks for passing the questionnaire", style=COMMON_TEXT),
            alignment=ft.Alignment.CENTER,
            on_dismiss=go_to_pass,
        )
        page.show_dialog(result_modal if loaded_form["is_test"] else redeemed_modal)
        save_results(loaded_results)

    if loaded_form["questions"]:
        form_container = ft.Container(
            expand=True,
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
            padding=ft.Padding.only(left=64, right=64, bottom=8, top=0),
            content=ft.Column(
                scroll=ft.ScrollMode.AUTO,
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                controls=[
                    ft.Container(
                        padding=16,
                        border_radius=8,
                        bgcolor="#FF6BA1",
                        content=ft.Text(
                            value=loaded_form["name"],
                            style=COMMON_TEXT,
                            size=32,
                        )
                    ),
                    questions_column := ft.Column(
                        controls=[
                            ft.Container(
                                bgcolor="#F06292",
                                border_radius=8,
                                padding=16,
                                content=ft.Column(
                                    controls=[
                                                 ft.Container(
                                                     image=ft.DecorationImage(
                                                         src="Dotted_pattern_dark.jpg",
                                                         scale=10,
                                                         repeat=ft.ImageRepeat.REPEAT,
                                                     ),
                                                     expand=True,
                                                     border_radius=8,
                                                     padding=16,
                                                     content=ft.Row(
                                                         [
                                                             ft.Text(
                                                                 value=question["question"],
                                                                 style=COMMON_TEXT,
                                                             )
                                                         ]
                                                     )
                                                 ),
                                             ] + [ft.Checkbox(label=answer, data=answer in question["correct_answers"],
                                                              **cb_style) for
                                                  answer in question["answers"]]
                                )
                            ) for question in loaded_form["questions"]
                        ]
                    ),
                    ft.Row(
                        alignment=ft.MainAxisAlignment.END,
                        controls=[
                            submit_button := ft.Button(content=ft.Text(value="Submit results", style=COMMON_TEXT),
                                                       on_click=calculate_result, style=COMMON_BUTTON),
                        ]
                    )
                ]
            )
        )
    else:
        form_container = ft.Row(
            expand=True,
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    padding=16,
                    content=ft.Text(
                        value="This form has no questions in it.\nTry adding questions with editor.",
                        style=COMMON_TEXT,
                        size=24,
                    ),
                    border_radius=8,
                    bgcolor=ft.Colors.RED_600,
                )
            ]
        )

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
                                    bgcolor="#ED407A",
                                    automatically_imply_leading=False,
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
