import flet as ft
from views import *


def main(page: ft.Page):
    page.bgcolor = "#F06292"
    page.window.icon = "icon.ico"
    page.fonts={
        "Comic Sans MS": 'Comic Sans MS.ttf',
    }

    def route_change():
        page.views.clear()
        page.views.append(view_starter(page))
        if page.route == "/login":
            page.views.append(view_login(page))

        if page.route == "/register":
            page.views.append(view_register(page))

        if page.route == "/main":
            page.views.append(view_main(page))

        if page.route.startswith("/edit/"):
            page.views.append(view_edit(page, page.route.split("/")[-1]))

        if page.route == ("/pass"):
            page.views.append(view_pass_menu(page))

        if page.route.startswith("/pass/"):
            page.views.append(view_pass(page, page.route.split("/")[-1]))

        page.update()

    async def view_pop(e):

        if len(page.views) > 1:
            page.views.pop()

            await page.push_route(page.views[-1].route)

    page.on_route_change = route_change

    page.on_view_pop = view_pop

    route_change()


if __name__ == '__main__':
    ft.run(main, view=ft.AppView.WEB_BROWSER)
    print("")