import flet as ft


class FoodManagerApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "Food Manager"
        self.page.window.width = 1000
        self.page.window.height = 700

        # 这里可以集成你的agents、services等模块
        # from agents.crew import Crew
        # from services.nutrition_api import NutritionAPI

    def build(self):
        # 顶部导航栏
        appbar = ft.AppBar(
            title=ft.Text("Food Manager - 智能饮食管理", color=ft.Colors.WHITE),
            bgcolor=ft.Colors.BLUE_600,
            actions=[
                ft.IconButton(ft.Icons.SETTINGS, tooltip="设置"),
            ]
        )

        # 侧边栏菜单
        sidebar = ft.Container(
            width=200,
            bgcolor=ft.Colors.BLUE_GREY_50,
            padding=10,
            content=ft.Column([
                ft.Text("菜单", size=18, weight=ft.FontWeight.BOLD),
                ft.ListTile(
                    leading=ft.Icon(ft.Icons.HOME),
                    title=ft.Text("主页"),
                    selected=True,
                ),
                ft.ListTile(
                    leading=ft.Icon(ft.Icons.RESTAURANT),
                    title=ft.Text("食谱推荐"),
                ),
                ft.ListTile(
                    leading=ft.Icon(ft.Icons.ANALYTICS),
                    title=ft.Text("营养分析"),
                ),
                ft.ListTile(
                    leading=ft.Icon(ft.Icons.PERSON),
                    title=ft.Text("个人信息"),
                ),
            ])
        )

        # 主内容区域
        main_content = ft.Container(
            expand=True,
            padding=20,
            content=ft.Column([
                ft.Text("今日饮食概览", size=24, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                ft.Row([
                    ft.Card(
                        content=ft.Container(
                            padding=20,
                            content=ft.Column([
                                ft.Text("摄入卡路里", size=14),
                                ft.Text("1,250 kcal", size=28, color=ft.Colors.ORANGE),
                            ])
                        )
                    ),
                    ft.Card(
                        content=ft.Container(
                            padding=20,
                            content=ft.Column([
                                ft.Text("蛋白质", size=14),
                                ft.Text("85g", size=28, color=ft.Colors.BLUE),
                            ])
                        )
                    ),
                    ft.Card(
                        content=ft.Container(
                            padding=20,
                            content=ft.Column([
                                ft.Text("碳水化合物", size=14),
                                ft.Text("150g", size=28, color=ft.Colors.GREEN),
                            ])
                        )
                    ),
                ]),
                ft.Button(
                    "添加饮食记录",
                    icon=ft.Icons.ADD,
                    on_click=self.add_food_record,
                ),
            ])
        )

        return ft.Column([
            appbar,
            ft.Row([sidebar, main_content], expand=True),
        ])

    def add_food_record(self, e):
        # 这里可以调用你的services模块
        snake_bar = ft.SnackBar(content=ft.Text("添加饮食记录功能开发中..."))
        self.page.show_dialog(snake_bar)


def main(page: ft.Page):
    app = FoodManagerApp(page)
    page.add(app.build())


if __name__ == "__main__":
    ft.run(main)